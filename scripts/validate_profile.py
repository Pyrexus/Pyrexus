import collections
import datetime
import html.parser
import json
import pathlib
import re
import xml.etree.ElementTree as element_tree


ROOT = pathlib.Path(__file__).resolve().parents[1]


class ReferenceParser(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.references = []

    def handle_starttag(self, tag, attributes):
        attributes = dict(attributes)
        if tag == "img":
            assert attributes.get("alt"), "Image is missing alternative text"
        for name in ("src", "srcset", "href"):
            if name in attributes:
                self.references.append(attributes[name])


def main():
    data = json.loads((ROOT / "output/profile.json").read_text())
    assert data["owner"] == "Pyrexus"
    assert data["scope"] == "verified-public-repositories-only"
    repositories = data["repositories"]
    assert len({repository["name"] for repository in repositories}) == len(repositories)
    assert data["statistics"]["public_repositories"] == len(repositories)
    assert data["statistics"]["stars"] == sum(repository["stars"] for repository in repositories)
    assert data["statistics"]["forks"] == sum(repository["forks"] for repository in repositories)
    languages = collections.Counter(repository["language"] for repository in repositories if repository["language"] and repository["name"].lower() != "pyrexus")
    assert dict(languages) == data["languages"]
    cells = data["calendar"]["cells"]
    assert len(cells) == 365
    assert len({cell["date"] for cell in cells}) == 365
    assert data["calendar"]["total"] == sum(cell["count"] for cell in cells)
    for previous, current in zip(cells, cells[1:]):
        assert datetime.date.fromisoformat(current["date"]) - datetime.date.fromisoformat(previous["date"]) == datetime.timedelta(days=1)
    for cell in cells:
        assert isinstance(cell["count"], int) and cell["count"] >= 0
        assert cell["count"] == sum(cell["categories"].values())
        assert 0 <= cell["level"] <= 4
        assert (cell["level"] == 0) == (cell["count"] == 0)
    expected = ["overview-light.svg", "overview-dark.svg", "languages-light.svg", "languages-dark.svg", "activity-light.svg", "activity-dark.svg", "github-contribution-grid-snake.svg", "github-contribution-grid-snake-dark.svg"]
    expected += [f"hero-{device}-{theme}{motion}.svg" for device in ("desktop", "mobile") for theme in ("light", "dark") for motion in ("", "-still")]
    expected += [f"lastwave-{device}{motion}.svg" for device in ("desktop", "mobile") for motion in ("", "-still")]
    for filename in expected:
        assert (ROOT / "output" / filename).is_file(), filename
    svg_files = list((ROOT / "assets").rglob("*.svg")) + list((ROOT / "output").glob("*.svg"))
    for path in svg_files:
        document = element_tree.parse(path)
        assert document.getroot().tag == "{http://www.w3.org/2000/svg}svg", path
        text = re.sub(r"data:image/jpeg;base64,[A-Za-z0-9+/=]+", "", path.read_text())
        assert "<script" not in text.lower(), path
        assert not re.search(r'(?:href|src)\s*=\s*[\"\']\s*javascript:', text, re.IGNORECASE), path
        assert "NaN" not in text and "undefined" not in text, path
        assert not re.search(r'(?:href|src)=[\"\']https?://', text), path
        if "snake" in path.name:
            assert "@keyframes" in text and "animation" in text, path
    for path in [ROOT / "README.md", ROOT / "docs/PUBLIC-AUDIT.md", ROOT / "docs/MAINTENANCE.md", ROOT / "output/statistics.md"]:
        text = path.read_text()
        parser = ReferenceParser()
        parser.feed(text)
        references = parser.references + re.findall(r'\]\(([^\s)]+)\)', text)
        for reference in references:
            if reference.startswith(("https://", "mailto:", "#")):
                continue
            assert not reference.startswith(("http://", "javascript:", "data:")), reference
            target = reference.split("#")[0]
            if target:
                assert (path.parent / target).exists(), f"Broken reference in {path.name}: {reference}"
    secret_patterns = [r"gh[pousr]_[A-Za-z0-9]{20,}", r"github_pat_[A-Za-z0-9_]{20,}", r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----", r"AKIA[A-Z0-9]{16}"]
    for path in ROOT.rglob("*"):
        if not path.is_file() or any(part in {".git", "node_modules", "__pycache__", "verification"} for part in path.relative_to(ROOT).parts):
            continue
        text = path.read_text(errors="replace")
        for pattern in secret_patterns:
            assert not re.search(pattern, text), f"Potential credential in {path.relative_to(ROOT)}"
    print(f"Validated {len(svg_files)} SVG assets, 365 public dates, repository totals, local references, and credential patterns")


if __name__ == "__main__":
    main()
