import { createServer } from 'node:http';
import { readFile, writeFile } from 'node:fs/promises';
import { generateSnakeAnimation } from 'generate-snake-animation/generateSnakeAnimation.js';

const profile = JSON.parse(await readFile(new URL('../output/profile.json', import.meta.url), 'utf8'));
if (profile.owner !== 'Pyrexus' || profile.scope !== 'verified-public-repositories-only') {
  throw new Error('A verified public calendar is required');
}

const levels = ['NONE', 'FIRST_QUARTILE', 'SECOND_QUARTILE', 'THIRD_QUARTILE', 'FOURTH_QUARTILE'];
const weeks = new Map();
for (const cell of profile.calendar.cells) {
  if (!weeks.has(cell.x)) weeks.set(cell.x, []);
  weeks.get(cell.x).push({
    date: cell.date,
    weekday: cell.y,
    contributionCount: cell.count,
    contributionLevel: levels[cell.level],
  });
}

const server = createServer(async (request, response) => {
  if (request.method !== 'POST' || request.url !== '/api/graphql') {
    response.writeHead(404).end();
    return;
  }
  let body = '';
  for await (const chunk of request) {
    body += chunk;
    if (body.length > 16384) {
      response.writeHead(413).end();
      return;
    }
  }
  try {
    const payload = JSON.parse(body);
    if (payload.variables?.login !== profile.owner) {
      response.writeHead(400).end();
      return;
    }
    response.writeHead(200, { 'Content-Type': 'application/json' });
    response.end(JSON.stringify({
      data: {
        user: {
          contributionsCollection: {
            contributionCalendar: {
              weeks: [...weeks.values()].map((contributionDays) => ({ contributionDays })),
            },
          },
        },
      },
    }));
  } catch {
    response.writeHead(400).end();
  }
});

await new Promise((resolve, reject) => {
  server.once('error', reject);
  server.listen(0, '127.0.0.1', resolve);
});

try {
  const results = await generateSnakeAnimation({
    platform: 'github',
    username: profile.owner,
    githubToken: 'public-calendar-local-adapter',
    baseUrl: `http://127.0.0.1:${server.address().port}`,
  }, [false, true].map((dark) => ({
    format: 'svg',
    drawOptions: {
      sizeCell: 16,
      sizeDot: 12,
      sizeDotBorderRadius: 2,
      colorDotBorder: dark ? '#26313b' : '#dbe3e8',
      colorEmpty: dark ? '#161b22' : '#edf2f4',
      colorDots: dark
        ? { 1: '#173f42', 2: '#22746d', 3: '#39a797', 4: '#70d8c0' }
        : { 1: '#cde8e1', 2: '#91cbbb', 3: '#4da78f', 4: '#25735f' },
      colorSnake: dark ? '#c2a6f5' : '#6e4c9a',
    },
    animationOptions: { stepDurationMs: 100, frameByStep: 1 },
  })));
  for (const [index, svg] of results.entries()) {
    if (!svg || !svg.includes('<svg')) throw new Error('Snake generation returned no SVG');
    const name = index === 0 ? 'github-contribution-grid-snake.svg' : 'github-contribution-grid-snake-dark.svg';
    await writeFile(new URL(`../output/${name}`, import.meta.url), svg);
  }
  console.log(`Generated light and dark snakes from ${profile.calendar.cells.length} verified public dates`);
} finally {
  await new Promise((resolve) => server.close(resolve));
}
