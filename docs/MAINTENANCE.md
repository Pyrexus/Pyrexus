# Profile maintenance

The profile is the public `Pyrexus/Pyrexus` repository. GitHub displays its root README on the account page.

## Daily assets

The **Refresh public profile assets** workflow runs daily at **06:17 UTC**, supports manual dispatch, and runs when its source files change. Pull requests validate generated assets without publishing them. The workflow produces light and dark statistics cards, a static public contribution graph, a classic animated contribution snake, a Markdown statistics fallback, and the public JSON used by all of them.

`scripts/collect_public.py` reads public user repositories, public PR searches, and dated GitHub contribution records. It accepts only unrestricted contribution records belonging to a repository explicitly marked public. It never requests restricted contribution totals, emails, sessions, or other personal account settings. Only the filtered public records reach disk. Counts cover a rolling 365-day UTC window. Connection pagination is supported, and limit checks fail rather than publish incomplete results.

`scripts/generate-snake.mjs` uses the maintained **[Platane/snk](https://github.com/Platane/snk)** generator, pinned as `generate-snake-animation@3.5.0` with npm integrity verification. Its loopback-only GraphQL adapter supplies the already-filtered real public calendar using the generator's supported `baseUrl` option. The generator receives a placeholder local token. It does not receive an account credential or fetch a second contribution calendar. This preserves the classic snake solver and SVG renderer while enforcing this profile's public-only data policy.

Generated files live in `output/` on `main`. The publishing job commits only that directory, with the GitHub Actions bot as author, and skips an unchanged result. Source pushes triggered solely by generated files do not rerun the workflow. A failed refresh leaves the last successful files intact. All README visuals are repository-hosted; no third-party statistics or badge service is needed at viewing time.

## Permissions and secrets

The workflow's top-level permissions are empty. The generation job has `contents: read`; the publishing job has `contents: write`. Both use the repository-scoped `GITHUB_TOKEN` provided automatically by GitHub. There are **no custom secrets or personal access tokens to configure**. Third-party Actions are pinned to commit SHAs; Dependabot checks npm and GitHub Actions weekly.

If Actions are disabled at an account or repository level, enable them under repository **Settings → Actions → General**. Organization or enterprise policies can restrict token write access independently. The repository's **Actions → Refresh public profile assets → Run workflow** control starts a manual refresh. GitHub may disable scheduled workflows after 60 days without repository activity; a successful daily asset commit normally keeps this repository active.

## Local verification

Use Python 3.12+ and Node.js 22+. Authenticate `gh` as an account able to read public GitHub data, or provide a read-only `GITHUB_TOKEN` in the environment.

```sh
npm ci --ignore-scripts
python3 scripts/collect_public.py
npm run snake
npm run validate
```

The validation script checks repository and calendar arithmetic, all generated SVGs, local Markdown/HTML image references, and common credential patterns. Live repository visibility, organization membership, merged PR evidence, README rendering, and responsive layouts should also be checked when editing the editorial content. The dated public audit records the initial selection; the automated statistics remain current independently.

## Visual assets

The hero artwork is repository-native SVG. Technology badges are stored locally and use [Simple Icons](https://github.com/simple-icons/simple-icons) icon paths under CC0. Badge labels remain accessible through README alternative text. Light and dark assets follow the reader's color scheme. The snake is inside a disclosure panel so readers can choose to view motion; the static graph remains visible by default.

[Return to the profile](../README.md)
