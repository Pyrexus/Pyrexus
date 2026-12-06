"""Build the static Pyrexus profile artwork; activity data has its own collector."""

from html import escape
from pathlib import Path


ASSETS = Path(__file__).resolve().parents[1] / "assets"
PALETTES = {
    "dark": dict(bg="#141619", surface="#1D2025", ink="#F6F1E9", muted="#ADB1B9", line="#30343B",
                 peach="#FFB482", mint="#90D5CD", blue="#A7BDF4", peach_bg="#35271F", mint_bg="#213431", blue_bg="#252F42"),
    "light": dict(bg="#FBF7F1", surface="#F1ECE5", ink="#262A2D", muted="#63686D", line="#DED7CE",
                  peach="#9A451C", mint="#246C67", blue="#405E9B", peach_bg="#F8DFCB", mint_bg="#DDECE6", blue_bg="#E1E7F4"),
}
PROJECTS = [
    dict(slug="quanta", name="Quanta Share", label="ANDROID / MIT", accent="peach", icon="share",
         lines=["Share files. Resume transfers.", "Know your download arrived intact."], stack="KOTLIN  /  JETPACK COMPOSE"),
    dict(slug="lastwave", name="LastWave", label="OPEN-SOURCE CONTRIBUTOR", accent="mint", icon="music",
         lines=["Music, with the details cared for.", "Playback, lyrics, and scrobbling."], stack="NATIVE  /  DESKTOP  /  CLI"),
    dict(slug="chess", name="Chess Vision Coach", label="COMPUTER VISION", accent="blue", icon="chess",
         lines=["A real board. A second pair of eyes.", "Camera-based Stockfish analysis."], stack="PYTHON  /  OPENCV  /  FASTAPI"),
    dict(slug="ledger", name="Financial Ledger", label="OFFLINE-FIRST WEB APP", accent="peach", icon="ledger",
         lines=["Keep track, even without a connection.", "Local saves with cloud sync."], stack="REACT  /  TYPESCRIPT  /  CLOUDFLARE"),
    dict(slug="userbot", name="TG AI Userbot", label="EDGE / AUTOMATION", accent="mint", icon="bot",
         lines=["An AI assistant inside Telegram.", "Web search and encrypted sessions."], stack="TYPESCRIPT  /  WORKERS  /  DURABLE OBJECTS"),
    dict(slug="gitpulse", name="GitPulse", label="DEVELOPER TOOLS", accent="blue", icon="git",
         lines=["Your GitHub, right inside Telegram.", "Issues, PRs, CI, and release updates."], stack="PYTHON  /  AIOGRAM  /  POSTGRESQL"),
]


def text(x, y, content, size=16, color="ink", weight=400, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{{{color}}}" {extra}>{escape(content)}</text>'


def mono(x, y, content, size=10, color="muted"):
    return text(x, y, content, size, color, extra='class="mono" letter-spacing="1.2"')


def svg(width, height, title, content, colors):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title">\n'
        f'<title id="title">{escape(title)}</title>\n'
        '<style>text{font-family:Segoe UI,Arial,sans-serif}.mono{font-family:Consolas,monospace}</style>\n'
        + content.format(**colors) + "\n</svg>\n"
    )


def hero(colors):
    content = '<rect width="880" height="292" rx="24" fill="{bg}"/>'
    content += '<path d="M32 32h28" stroke="{peach}" stroke-width="3"/>'
    content += mono(72, 36, "AYUSH K / @PYREXUS", 12)
    content += text(32, 84, "Hey, I'm", 23, "muted")
    content += text(27, 169, "Ayush.", 96, weight=650, extra='letter-spacing="-5"')
    content += '<path d="M35 185h97" stroke="{peach}" stroke-width="5" stroke-linecap="round"/>'
    content += text(34, 219, "I build apps, bots, and the systems behind them.", 18)
    for x, width, label, color in [(34, 102, "ANDROID", "peach"), (146, 72, "WEB", "mint"), (228, 138, "AUTOMATION", "blue")]:
        content += f'<rect x="{x}" y="242" width="{width}" height="28" rx="14" fill="{{{color}_bg}}"/>'
        content += mono(x + 16, 260, label, 10, color)
    content += '<g transform="translate(634 38)">'
    content += '<circle cx="105" cy="105" r="97" fill="none" stroke="{line}"/>'
    content += '<circle cx="105" cy="105" r="72" fill="none" stroke="{line}" stroke-dasharray="3 8"/>'
    content += '<path d="M66 170V40h65c49 0 49 70 0 70H86" fill="none" stroke="{peach}" stroke-width="24" stroke-linejoin="round"/>'
    content += '<path d="M115 145h53m-15-15 15 15-15 15" fill="none" stroke="{mint}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    content += '<circle cx="12" cy="77" r="8" fill="{mint}"/><circle cx="168" cy="31" r="5" fill="{blue}"/>'
    content += '</g>'
    content += mono(666, 271, "BUILD. LEARN. SHARE.", 10)
    return svg(880, 292, "Hey, I'm Ayush. Pyrexus — Android, web, and automation.", content, colors)


def mobile_hero(colors):
    content = '<rect width="520" height="288" rx="24" fill="{bg}"/>'
    content += mono(24, 34, "AYUSH K / @PYREXUS", 12)
    content += text(24, 80, "Hey, I'm", 23, "muted")
    content += text(19, 158, "Ayush.", 86, weight=650, extra='letter-spacing="-4"')
    content += '<path d="M25 174h80" stroke="{peach}" stroke-width="4" stroke-linecap="round"/>'
    content += text(24, 207, "I build apps, bots, and", 18)
    content += text(24, 231, "the systems behind them.", 18)
    content += '<circle cx="413" cy="123" r="70" fill="none" stroke="{line}"/>'
    content += '<path d="M387 162V84h38c29 0 29 42 0 42h-25" fill="none" stroke="{peach}" stroke-width="16" stroke-linejoin="round"/>'
    content += '<circle cx="345" cy="107" r="6" fill="{mint}"/>'
    content += mono(24, 265, "ANDROID / WEB / AUTOMATION", 11, "peach")
    return svg(520, 288, "Hey, I'm Ayush. Pyrexus — Android, web, and automation.", content, colors)


def icon(name):
    paths = {
        "share": '<path d="M12 23h25m-7-7 7 7-7 7M36 36H11m7-7-7 7 7 7"/>',
        "music": '<path d="M14 32V18l22-5v18M14 23l22-5"/><ellipse cx="9" cy="34" rx="5" ry="4"/><ellipse cx="31" cy="33" rx="5" ry="4"/>',
        "chess": '<path d="M12 12h24v24H12zM12 24h24M24 12v24"/><path d="M12 12h12v12H12zM24 24h12v12H24z" fill="currentColor" stroke="none"/>',
        "ledger": '<path d="M12 10h24v30H12zM18 18h12M18 24h7M18 31h4m6 0h2"/>',
        "bot": '<rect x="9" y="14" width="30" height="25" rx="8"/><path d="M24 8v6M16 24h1m14 0h1M19 32h10"/>',
        "git": '<path d="M15 13v23m18-23v7c0 7-18 3-18 10"/><circle cx="15" cy="10" r="4"/><circle cx="15" cy="39" r="4"/><circle cx="33" cy="10" r="4"/>',
    }
    return '<g fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">' + paths[name] + '</g>'


def project_card(project, colors):
    accent = project["accent"]
    content = '<rect x=".5" y=".5" width="419" height="219" rx="20" fill="{surface}" stroke="{line}"/>'
    content += f'<rect x="22" y="20" width="48" height="48" rx="14" fill="{{{accent}_bg}}"/>'
    content += f'<g transform="translate(22 20)" color="{{{accent}}}">{icon(project["icon"])}</g>'
    content += '<path d="M372 35h17v17m-18 1 17-17" fill="none" stroke="{muted}" stroke-width="1.5"/>'
    content += mono(84, 47, project["label"], 10, accent)
    content += text(22, 104, project["name"], 27, weight=650, extra='letter-spacing="-.7"')
    for y, line in zip([136, 158], project["lines"]):
        content += text(22, y, line, 15, "muted")
    content += '<path d="M22 179h376" stroke="{line}"/>'
    content += mono(22, 202, project["stack"], 10, accent)
    title = project["name"] + " — " + " ".join(project["lines"])
    if project["slug"] == "lastwave":
        title = "LastWave contributor — playback, lyrics, and scrobbling across Native, Desktop, and CLI."
    return svg(420, 220, title, content, colors)


def main():
    ASSETS.mkdir(exist_ok=True)
    for theme, colors in PALETTES.items():
        (ASSETS / f"hero-{theme}.svg").write_text(hero(colors), encoding="utf-8")
        (ASSETS / f"hero-mobile-{theme}.svg").write_text(mobile_hero(colors), encoding="utf-8")
        for project in PROJECTS:
            (ASSETS / f"project-{project['slug']}-{theme}.svg").write_text(project_card(project, colors), encoding="utf-8")
    print("Generated 16 original light/dark Pyrexus profile assets")


if __name__ == "__main__":
    main()
