"""Build the editorial profile artwork.

All type is converted to outlines, so it looks the same on every device.

    python scripts/build_editorial.py          # everything
    python scripts/build_editorial.py --daily  # data-driven art only (used by CI)
"""

import base64
import json
import math
import re
import sys
from html import escape
from pathlib import Path

import uharfbuzz as hb

import collect_public

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output"
ASSETS = ROOT / "assets"
LIME, BLACK = "#C6F500", "#0B0D0F"
THEMES = {"light": {"ink": "#0B0D0F", "muted": "#57606A", "panel": "#F6F8FA", "border": "#D1D9E0"}, "dark": {"ink": "#F4F6F8", "muted": "#9198A1", "panel": "#151B23", "border": "#3D444D"}}
PHONE = (520, 978)
MIN_WIDTH, MAX_WIDTH = 50, 150
FACES = {name: hb.Face(hb.Blob.from_file_path(str(ASSETS / "fonts" / f"{name}.ttf"))) for name in ("Anybody", "InstrumentSans")}

PROJECTS = [
    dict(slug="solaris", title="Solaris", stack="TypeScript, React, Three.js",
         text="A real-time solar system in the browser, with eight planets and 22 moons to fly between."),
    dict(slug="ironkey", title="IronKey", stack="Kotlin, Material 3, AES-256-GCM",
         text="A two-factor authenticator that stays offline. It never asks for internet permission."),
    dict(slug="dig", title="Dig & Dash", stack="Phaser 4, React Three Fiber, Hono",
         text="A cave survival game with an AI companion. Play it in the browser, nothing to install."),
    dict(slug="sentinel", title="Sentinel", stack="TypeScript, Hono, PostgreSQL, Gemini",
         text="A digital safety copilot. Paste a suspicious message and see what gives the scam away."),
    dict(slug="chess", title="Chess Vision", stack="Python, OpenCV, Stockfish",
         text="Point your phone at a real chess board and get the next move drawn on top of it."),
    dict(slug="ledger", title="Ledger", stack="React, TypeScript, Workers, D1",
         text="A daily book for currency trades. It saves offline and syncs when you reconnect."),
    dict(slug="cluster", title="Phone Cluster", stack="Android, Termux, k3s",
         text="An engineering handbook for turning ten discarded phones into a self-hosted cloud."),
    dict(slug="cli", title="LastWave CLI", stack="Rust, for Windows, Linux and macOS",
         text="YouTube Music and your lossless library in the terminal. I'm the lead contributor."),
]
QUANTA = [
    ("Share", "Android app, open source", "Resumable transfers, verified downloads, no account needed."),
    ("Cloud", "Backend and API, closed source", "Storage, uploads and sharing behind one documented API."),
    ("Search", "API, closed source", "A search API made for AI apps and RAG pipelines."),
]


ROLES = ["Android apps", "web apps", "backends and APIs", "Telegram bots", "AI tools", "3D for the browser"]
# (label, icon file in assets/icons or None). A star marks the languages behind most of the public code.
STACK = [
    ("Languages", [("Python*", "python"), ("TypeScript*", "typescript"), ("Kotlin*", "kotlin"), ("JavaScript", "javascript"),
                   ("Java", "openjdk"), ("Dart", "dart"), ("Go", "go"), ("Rust", "rust"), ("C", "c"), ("C++", "cplusplus")]),
    ("Mobile", [("Android", "android"), ("Jetpack Compose", "jetpackcompose"), ("Material 3", "materialdesign"), ("Flutter", "flutter")]),
    ("Frontend", [("React", "react"), ("HTML5", "html5"), ("CSS3", "css"), ("Three.js", "threedotjs"), ("WebGL", "webgl"), ("Phaser", None)]),
    ("Backend", [("Node.js", "nodedotjs"), ("FastAPI", "fastapi"), ("Hono", "hono"), ("REST APIs", None), ("WebSockets", None), ("Async programming", None),
                 ("Telegram Bot API", "telegram"), ("aiogram", None), ("grammY", None)]),
    ("AI", [("LLM integrations", None), ("RAG pipelines", None), ("Neural networks", None), ("Machine learning", None),
            ("Prompt engineering", None), ("Model orchestration", None), ("Groq", None), ("Gemini", "googlegemini"), ("OpenCV", "opencv")]),
    ("Data", [("PostgreSQL", "postgresql"), ("MongoDB", "mongodb"), ("Redis", "redis"), ("SQLAlchemy", "sqlalchemy")]),
    ("Cloud", [("Cloudflare Workers", "cloudflareworkers"), ("Cloudflare Pages", "cloudflarepages"), ("Railway", "railway"),
               ("Docker", "docker"), ("Nginx", "nginx"), ("CI/CD", "githubactions"), ("Serverless", None), ("Reverse proxies", None), ("VPS", None), ("SSH", None), ("DNS", None)]),
    ("Tools", [("Linux", "linux"), ("Fedora", "fedora"), ("Ubuntu", "ubuntu"), ("Termux", "gnubash"), ("Git", "git"),
               ("GitHub CLI", "github"), ("npm", "npm"), ("VS Code", None), ("Codex CLI", None)]),
]
BUTTONS = [("repos", "View all my repositories"), ("telegram", "Telegram"), ("linkedin", "LinkedIn"), ("email", "Email")]


def number(value):
    return f"{value:.1f}".rstrip("0").rstrip(".").replace("-0", "0") if abs(value) < 0.05 else f"{value:.1f}".rstrip("0").rstrip(".")


def make_font(name, **axes):
    font = hb.Font(FACES[name])
    font.set_variations(axes)
    return font


class Pen:
    """Collects glyph outlines as SVG path data, scaled and flipped."""

    def __init__(self, x, y, scale):
        self.x, self.y, self.scale, self.parts = x, y, scale, []

    def add(self, command, *points):
        pairs = zip(points[::2], points[1::2])
        self.parts.append(command + " ".join(f"{number(self.x + px * self.scale)} {number(self.y - py * self.scale)}" for px, py in pairs))


FUNCS = hb.DrawFuncs()
FUNCS.set_move_to_func(lambda x, y, pen: pen.add("M", x, y))
FUNCS.set_line_to_func(lambda x, y, pen: pen.add("L", x, y))
FUNCS.set_quadratic_to_func(lambda a, b, x, y, pen: pen.add("Q", a, b, x, y))
FUNCS.set_cubic_to_func(lambda a, b, c, d, x, y, pen: pen.add("C", a, b, c, d, x, y))
FUNCS.set_close_path_func(lambda pen: pen.parts.append("Z"))


def shape(font, content):
    buffer = hb.Buffer()
    buffer.add_str(content)
    buffer.guess_segment_properties()
    hb.shape(font, buffer, {"kern": True, "tnum": False})
    return buffer


def measure(content, size, font):
    return sum(p.x_advance for p in shape(font, content).glyph_positions) * size / font.face.upem


def outline(content, x, y, size, font):
    buffer, scale, parts = shape(font, content), size / font.face.upem, []
    for info, position in zip(buffer.glyph_infos, buffer.glyph_positions):
        pen = Pen(x + position.x_offset * scale, y, scale)
        font.draw_glyph(info.codepoint, FUNCS, pen)
        parts += pen.parts
        x += position.x_advance * scale
    return "".join(parts)


BODY = make_font("InstrumentSans", wght=450, wdth=100)
BOLD = make_font("InstrumentSans", wght=650, wdth=100)
DISPLAY = make_font("Anybody", wght=800, wdth=100)


def line(content, x, y, size, fill, font=BODY, align="left"):
    if align == "right":
        x -= measure(content, size, font)
    return f'<path fill="{fill}" d="{outline(content, x, y, size, font)}"/>'


def paragraph(content, x, y, size, leading, width, fill):
    rows = [""]
    for word in content.split():
        candidate = f"{rows[-1]} {word}".strip()
        if rows[-1] and measure(candidate, size, BODY) > width:
            rows.append(word)
        else:
            rows[-1] = candidate
    return "".join(line(row, x, y + index * leading, size, fill) for index, row in enumerate(rows)), y + len(rows) * leading


class Letters:
    """A word justified to an exact width, with a separate font width per letter."""

    def __init__(self, word, weight):
        self.word, self.weight, self.cache = word, weight, {}

    def glyph(self, letter, width):
        width = round(width, 1)
        if (letter, width) not in self.cache:
            font = make_font("Anybody", wght=self.weight, wdth=width)
            glyph = font.get_nominal_glyph(ord(letter))
            box = font.get_glyph_extents(glyph)
            self.cache[letter, width] = (font, glyph, font.get_glyph_h_advance(glyph), box.x_bearing, box.width)
        return self.cache[letter, width]

    def extent(self, widths):
        glyphs = [self.glyph(*pair) for pair in zip(self.word, widths)]
        last = glyphs[-1]
        return sum(g[2] for g in glyphs) - glyphs[0][3] - (last[2] - last[3] - last[4])

    def size_for(self, total, width=92):
        return total * FACES["Anybody"].upem / self.extent([width] * len(self.word))

    def fit(self, emphasis, spread, size, total):
        target = total * FACES["Anybody"].upem / size
        low, high = MIN_WIDTH - spread, MAX_WIDTH
        for _ in range(30):
            base = (low + high) / 2
            widths = [min(MAX_WIDTH, max(MIN_WIDTH, base + spread * value)) for value in emphasis]
            low, high = (base, high) if self.extent(widths) < target else (low, base)
        return widths

    def draw(self, widths, x, y, size):
        """Return [(path data, left edge)] for each letter."""
        scale, result = size / FACES["Anybody"].upem, []
        x -= self.glyph(self.word[0], widths[0])[3] * scale
        for letter, width in zip(self.word, widths):
            font, glyph, advance, bearing, _ = self.glyph(letter, width)
            pen = Pen(x, y, scale)
            font.draw_glyph(glyph, FUNCS, pen)
            result.append(("".join(pen.parts), x + bearing * scale))
            x += advance * scale
        return result


def morph(paths, times, duration, fill, ease):
    commands = {re.sub(r"[^A-Z]", "", path) for path in paths}
    assert len(commands) == 1, "Letter outlines cannot be interpolated"
    splines = ";".join([ease] * (len(paths) - 1))
    return (f'<path fill="{fill}" d="{paths[0]}"><animate attributeName="d" dur="{duration}s" repeatCount="indefinite" calcMode="spline" '
            f'keyTimes="{";".join(times)}" keySplines="{splines}" values="{";".join(paths)}"/></path>')


def document(width, height, title, content):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(title)}">'
            f"<title>{escape(title)}</title>{content}</svg>\n")


def rotating_role(x, y, size, animated):
    """'I build' followed by a lime label that rolls through ROLES."""
    colors_x = x + measure("I build ", size, BODY) + 4
    top, height, pad = y - size * 1.02, size * 1.42, size * 0.38
    widths = [measure(role, size, BOLD) + 2 * pad for role in ROLES]
    if not animated:
        return colors_x, f'<rect x="{number(colors_x)}" y="{number(top)}" width="{number(widths[0])}" height="{number(height)}" fill="{LIME}"/>' + line(ROLES[0], colors_x + pad, y, size, BLACK, BOLD)
    count, slot = len(ROLES), 2.4
    duration, move = count * slot, 0.45 / (count * slot)
    times, offsets, boxes = ["0"], ["0 0"], [number(widths[0])]
    for index in range(count):
        end = (index + 1) / count
        following = (index + 1) % count
        times += [f"{end - move:.4f}", f"{end:.4f}"]
        offsets += [f"0 {number(-index * height)}", f"0 {number(-(index + 1) * height)}"]
        boxes += [number(widths[index]), number(widths[following])]
    ease = ";".join(["0 0 1 1", ".6 0 .2 1"] * count)
    timing = f'dur="{duration:g}s" repeatCount="indefinite" calcMode="spline" keyTimes="{";".join(times)}" keySplines="{ease}"'
    box = (f'<rect x="{number(colors_x)}" y="{number(top)}" width="{number(widths[0])}" height="{number(height)}"%s>'
           f'<animate attributeName="width" {timing} values="{";".join(boxes)}"/></rect>')
    words = "".join(line(role, colors_x + pad, y + index * height, size, BLACK, BOLD) for index, role in enumerate(ROLES + ROLES[:1]))
    return colors_x, (f'<defs><clipPath id="role">{box % ""}</clipPath></defs>' + box % f' fill="{LIME}"' +
                      f'<g clip-path="url(#role)"><g><animateTransform attributeName="transform" type="translate" {timing} values="{";".join(offsets)}"/>{words}</g></g>')


def activity(data, x, y, width, height, colors, animated):
    """One bar per week for the last 52 weeks; the best week is lime-capped."""
    cells = data["calendar"]["cells"][-364:]
    weeks = [sum(day["count"] for day in cells[i:i + 7]) for i in range(0, 364, 7)]
    peak, step = max(weeks) or 1, width / 52
    content = ""
    for index, count in enumerate(weeks):
        bar = max(2, height * math.sqrt(count / peak))
        fill = LIME if count == peak else colors["ink"] if count else colors["border"]
        edge = f' stroke="{colors["ink"]}" stroke-width="1"' if count == peak else ""
        attributes = f'x="{number(x + index * step)}" width="{number(step - 2.5)}" fill="{fill}"{edge}'
        if animated and count:
            start = 0.2 + index * 0.02
            motion = f'begin="0s" dur="{start + 0.7:.2f}s" calcMode="spline" keyTimes="0;{start / (start + 0.7):.3f};1" keySplines="0 0 1 1;.2 .7 .2 1"'
            content += (f'<rect {attributes} y="{number(y - bar)}" height="{number(bar)}"><animate attributeName="height" {motion} values="2;2;{number(bar)}"/>'
                        f'<animate attributeName="y" {motion} values="{number(y - 2)};{number(y - 2)};{number(y - bar)}"/></rect>')
        else:
            content += f'<rect {attributes} y="{number(y - bar)}" height="{number(bar)}"/>'
    return content, sum(weeks)


def hero(data, theme, mobile, animated):
    colors = THEMES[theme]
    name_font = make_font("Anybody", wght=800, wdth=100)
    if mobile:
        width, x, photo_size, y, name_size, role_size = 400, 0, 124, 0, 44, 21
        content = f'<image width="{photo_size}" height="{photo_size}" href="{photo("avatar")}"/>'
        content += line("Hi, I'm", 144, 48, 20, colors["muted"]) + line("Ayush K.", 142, 94, name_size, colors["ink"], name_font)
        y = 168
    else:
        width, x, photo_size, name_size, role_size = 880, 312, 280, 68, 25
        content = f'<image width="{photo_size}" height="{photo_size}" href="{photo("avatar")}"/>'
        content += line("Hi, I'm", x, 25, 24, colors["muted"]) + line("Ayush K.", x - 3, 86, name_size, colors["ink"], name_font)
        y = 134
    content += line("I build", x, y, role_size, colors["ink"])
    content += rotating_role(x, y, role_size, animated)[1]
    y += 36
    content += line("First-year B.Tech student in Computer Engineering", x, y, 16 if mobile else 18, colors["ink"])
    base = y + 70 if mobile else 252
    bars, total = activity(data, x, base, width - x, 44 if mobile else 56, colors, animated)
    content += bars + line(f"{total:,} public contributions in the last 52 weeks", x, base + 24, 14, colors["muted"])
    roles = ", ".join(ROLES)
    return document(width, round(base + 32), f"Hi, I'm Ayush K. I build {roles}. First-year B.Tech student in Computer Engineering. {total:,} public contributions in the last 52 weeks.", content)


def icon(name, x, y, size, fill):
    path = re.search(r'<path d="([^"]+)"', (ASSETS / "icons" / f"{name}.svg").read_text(encoding="utf-8")).group(1)
    return f'<path fill="{fill}" transform="translate({number(x)} {number(y)}) scale({size / 24:.4f})" d="{path}"/>'


def stack(theme, mobile):
    colors = THEMES[theme]
    width, left, size = (400, 0, 16) if mobile else (880, 150, 17)
    row_height, glyph, y, content = 32, 17, 22, ""
    for section, (label, items) in enumerate(STACK):
        if section:
            content += f'<rect y="{number(y - 28)}" width="{width}" height="1" fill="{colors["border"]}"/>'
        content += line(label, 0, y, 20, colors["ink"], DISPLAY)
        if mobile:
            y += 32
        x = left
        for text, file in items:
            main, text = text.endswith("*"), text.rstrip("*")
            item_width = measure(text, size, BODY if not main else BOLD) + (glyph + 7 if file else 0)
            if x + item_width > width:
                x, y = left, y + row_height
            fill = BLACK if main else colors["ink"]
            if main:
                content += f'<rect x="{number(x)}" y="{number(y - 19)}" width="{number(item_width + 14)}" height="27" fill="{LIME}"/>'
                x += 7
            if file:
                content += icon(file, x, y - 14, glyph, fill)
            content += line(text, x + (glyph + 7 if file else 0), y, size, fill, BOLD if main else BODY)
            x += item_width + (15 if main else 22)
        y += 50
    content += f'<rect y="{number(y - 15)}" width="14" height="14" fill="{LIME}"/>' + line("The languages behind most of my public code", 22, y - 3, 14, colors["muted"])
    title = "My stack. " + " ".join(f"{label}: {', '.join(text.rstrip('*') for text, _ in items)}." for label, items in STACK)
    return document(width, round(y + 8), title, content)


def button(label, theme, primary):
    colors = THEMES[theme]
    width = round(measure(label, 16, BOLD) + 36)
    box = f'<rect width="{width}" height="42" fill="{LIME}"/>' if primary else f'<rect x="1" y="1" width="{width - 2}" height="40" fill="none" stroke="{colors["ink"]}" stroke-width="2"/>'
    return document(width, 42, label, box + line(label, 18, 26.5, 16, BLACK if primary else colors["ink"], BOLD))


def compact(value):
    if value >= 1_000_000:
        return f"{math.floor(value / 100_000) / 10:g}M"
    return f"{value // 1000}K" if value >= 100_000 else f"{value:,}"


def lastwave(stats, mobile, animated):
    width, margin = (400, 20) if mobile else (880, 32)
    inner = width - 2 * margin
    words = [Letters("LAST", 850), Letters("WAVE", 850)] if mobile else [Letters("LASTWAVE", 850)]
    steps = 8 if animated else 1
    size = min(word.size_for(inner, 95) for word in words)
    cap = size * 0.675
    head = 44 if mobile else 50
    content = f'<rect width="{width}" height="100%" fill="{LIME}"/>'
    content += line("Core maintainer and org owner", margin, head, 15 if mobile else 17, BLACK, BOLD)
    if not mobile:
        content += line("Clash-Projects", width - margin, head, 17, BLACK, BOLD, "right")
    y = head + 26 + cap
    for row, word in enumerate(words):
        count, frames = len(word.word), []
        for step in range(steps):
            emphasis = [0.5 + 0.5 * math.cos(2 * math.pi * ((index + row * count) / 8 - step / 8)) for index in range(count)]
            frames.append([path for path, _ in word.draw(word.fit(emphasis, 75, size, inner), margin, y, size)])
        for index in range(count):
            if animated:
                sequence = [frame[index] for frame in frames] + [frames[0][index]]
                content += morph(sequence, [f"{i / steps:.4f}" for i in range(steps + 1)], 9, BLACK, "0 0 1 1")
            else:
                content += f'<path fill="{BLACK}" d="{frames[0][index]}"/>'
        y += cap + 16
    y -= cap - 14
    copy, y = paragraph("An open-source YouTube Music client for Android, with lossless playback, synced lyrics and Last.fm scrobbling.",
                        margin, y + 14, 17 if mobile else 20, 25 if mobile else 28, inner if mobile else 620, BLACK)
    content += copy
    metrics = [(compact(stats["stars"]), "GitHub stars"), (compact(stats["downloads"]), "release downloads"),
               (compact(stats["commits"]), "commits by me"), (compact(stats["merged_pull_requests"]), "my merged PRs")]
    columns, y = (2 if mobile else 4), y + (34 if mobile else 38)
    for index, (value, label) in enumerate(metrics):
        x, row_y = margin + (index % columns) * inner / columns, y + (index // columns) * 74
        content += line(value, x, row_y, 34 if mobile else 40, BLACK, DISPLAY) + line(label, x, row_y + 23, 14 if mobile else 15, BLACK)
    height = round(y + (len(metrics) // columns - 1) * 74 + (46 if mobile else 54))
    title = f"LastWave: {metrics[0][0]} stars, {metrics[1][0]} downloads, {metrics[2][0]} commits and {metrics[3][0]} merged pull requests by Ayush"
    return document(width, height, title, content)


def photo(slug):
    return "data:image/jpeg;base64," + base64.b64encode((ASSETS / "photos" / f"{slug}.jpg").read_bytes()).decode()


def quanta(theme, mobile):
    """Inverted poster: a black block on light pages, a white block on dark pages."""
    ground, ink = (BLACK, "#F4F6F8") if theme == "light" else ("#F4F6F8", BLACK)
    muted = "#A9B1BA" if theme == "light" else "#4B535C"
    width, margin = (400, 20) if mobile else (880, 32)
    copy_width = width - 2 * margin if mobile else 520
    word = Letters("QUANTA", 850)
    size = word.size_for(copy_width, 95)
    y = 44 if mobile else 50
    content = line("My biggest project", margin, y, 15 if mobile else 17, ink, BOLD)
    y += 26 + size * 0.675
    for path, _ in word.draw(word.fit([0] * 6, 0, size, copy_width), margin, y, size):
        content += f'<path fill="{ink}" d="{path}"/>'
    y += 38
    copy, y = paragraph("File sharing, cloud storage and search. I build the apps, the backend and the APIs.", margin, y,
                        17 if mobile else 20, 25 if mobile else 28, copy_width, ink)
    content += copy
    y += 20 if mobile else 24
    for name, kind, text in QUANTA:
        content += line(name, margin, y, 24 if mobile else 26, ink, DISPLAY)
        if mobile:
            content += line(kind, margin, y + 23, 14, muted, BOLD)
            copy, y = paragraph(text, margin, y + 45, 15, 21, copy_width, ink)
            content += copy
            y += 20
        else:
            content += line(kind, margin + 130, y - 7, 15, muted, BOLD) + line(text, margin + 130, y + 14, 15, ink)
            y += 58
    if mobile:
        height = y + 330
        photo_x, photo_y, photo_width = 60, y + 4, 280
    else:
        height = y - 12
        photo_x, photo_y, photo_width = 600, 50, 248
    photo_height = photo_width * PHONE[1] / PHONE[0]
    content += (f'<defs><clipPath id="phone"><path d="M{photo_x} {height}V{photo_y + 22}a22 22 0 0 1 22 -22h{photo_width - 44}a22 22 0 0 1 22 22V{height}z"/></clipPath></defs>'
                f'<image clip-path="url(#phone)" x="{photo_x}" y="{photo_y}" width="{photo_width}" height="{number(photo_height)}" href="{photo("quanta")}"/>'
                f'<path fill="none" stroke="{BLACK}" stroke-width="3" d="M{photo_x} {height}V{photo_y + 22}a22 22 0 0 1 22 -22h{photo_width - 44}a22 22 0 0 1 22 22V{height}"/>')
    title = "Quanta, my biggest project. " + " ".join(f"{name}: {kind}. {text}" for name, kind, text in QUANTA)
    return document(width, round(height), title, f'<rect width="{width}" height="100%" fill="{ground}"/>' + content)


def project(item, theme):
    colors = THEMES[theme]
    title_font = make_font("Anybody", wght=800, wdth=95)
    size = min(38, 372 * 38 / measure(item["title"], 38, title_font))
    content = f'<rect x="0.5" y="0.5" width="419" height="429" fill="{colors["panel"]}" stroke="{colors["border"]}"/>'
    content += f'<image x="1" y="1" width="418" height="268.7" href="{photo(item["slug"])}"/>'
    content += line(item["title"], 19, 314, size, colors["ink"], title_font)
    copy, y = paragraph(item["text"], 20, 344, 16, 23, 380, colors["ink"])
    assert y <= 391, item["slug"]
    content += copy + line(item["stack"], 20, 408, 14, colors["muted"], BOLD)
    return document(420, 442, f"{item['title']}: {item['text']} Built with {item['stack']}.", content)


def fetch_lastwave():
    repository = "Clash-Projects/LastWave-Native"
    downloads, page = 0, 1
    while True:
        releases = collect_public.api(f"repos/{repository}/releases?per_page=100&page={page}")
        downloads += sum(asset["download_count"] for release in releases for asset in release["assets"])
        if len(releases) < 100:
            break
        page += 1
    contributors = collect_public.api(f"repos/{repository}/contributors?per_page=100")
    merged = collect_public.api(f"search/issues?q=repo:{repository}+author:{collect_public.OWNER}+is:pr+is:merged&per_page=1")
    return {
        "stars": collect_public.api(f"repos/{repository}")["stargazers_count"],
        "downloads": downloads,
        "commits": next(person["contributions"] for person in contributors if person["login"] == collect_public.OWNER),
        "merged_pull_requests": merged["total_count"],
    }


def save(path, text):
    path.write_text(text, encoding="utf-8", newline="\n")


def main():
    data = json.loads((OUTPUT / "profile.json").read_text(encoding="utf-8"))
    stats = fetch_lastwave()
    save(OUTPUT / "lastwave.json", json.dumps(stats, indent=2) + "\n")
    for mobile in (False, True):
        device = "mobile" if mobile else "desktop"
        for animated in (True, False):
            motion = "" if animated else "-still"
            save(OUTPUT / f"lastwave-{device}{motion}.svg", lastwave(stats, mobile, animated))
            for theme in THEMES:
                save(OUTPUT / f"hero-{device}-{theme}{motion}.svg", hero(data, theme, mobile, animated))
    if "--daily" in sys.argv:
        return
    for theme in THEMES:
        for mobile in (False, True):
            save(ASSETS / f"quanta-{'mobile' if mobile else 'desktop'}-{theme}.svg", quanta(theme, mobile))
            save(ASSETS / f"stack-{'mobile' if mobile else 'desktop'}-{theme}.svg", stack(theme, mobile))
        for slug, label in BUTTONS:
            save(ASSETS / f"button-{slug}-{theme}.svg", button(label, theme, slug == "repos"))
        for item in PROJECTS:
            save(ASSETS / f"work-{item['slug']}-{theme}.svg", project(item, theme))


if __name__ == "__main__":
    main()
