import collections
import datetime
import html
import json
import os
import pathlib
import shutil
import subprocess
import urllib.error
import urllib.parse
import urllib.request


OWNER = "Pyrexus"
ROOT = pathlib.Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output"
UTC = datetime.timezone.utc
REPOSITORY_FIELDS = "isPrivate nameWithOwner"
CONNECTIONS = {
    "pullRequestContributions": f"pullRequest {{ repository {{ {REPOSITORY_FIELDS} }} }}",
    "issueContributions": f"issue {{ repository {{ {REPOSITORY_FIELDS} }} }}",
    "pullRequestReviewContributions": f"repository {{ {REPOSITORY_FIELDS} }}",
    "repositoryContributions": f"repository {{ {REPOSITORY_FIELDS} }}",
}
COLORS = {
    "TypeScript": ("#9A451C", "#FFB482"),
    "Python": ("#246C67", "#90D5CD"),
    "JavaScript": ("#8B661D", "#E4CE94"),
    "HTML": ("#A64D3E", "#D68D7A"),
    "Kotlin": ("#71569A", "#B9A5D5"),
    "Rust": ("#3F6978", "#8CABB5"),
}


def api(path, payload=None):
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token and shutil.which("gh"):
        command = ["gh", "api", path]
        if payload is not None:
            command += ["--input", "-"]
        result = subprocess.run(
            command,
            input=json.dumps(payload) if payload is not None else None,
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        if result.returncode:
            raise RuntimeError(f"GitHub request failed: {path.split('?')[0]}")
        return json.loads(result.stdout)
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "Pyrexus-public-profile",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(
        f"https://api.github.com/{path}",
        data=json.dumps(payload).encode() if payload is not None else None,
        headers=headers,
    )
    with urllib.request.urlopen(request, timeout=45) as response:
        return json.load(response)


def graphql(query, variables):
    response = api("graphql", {"query": query, "variables": variables})
    if response.get("errors"):
        raise RuntimeError("GitHub contribution query failed; no assets were published")
    user = response["data"]["user"]
    if not user:
        raise RuntimeError("Public GitHub user was not found")
    return user["contributionsCollection"]


def public_repository(repository):
    return isinstance(repository, dict) and repository.get("isPrivate") is False


def collect_repositories():
    repositories = []
    page = 1
    while True:
        batch = api(f"users/{OWNER}/repos?type=owner&per_page=100&page={page}")
        for repository in batch:
            if repository.get("private") is not False:
                continue
            if repository.get("visibility", "public") != "public":
                continue
            repositories.append({
                "name": repository["name"],
                "url": repository["html_url"],
                "language": repository["language"],
                "stars": repository["stargazers_count"],
                "forks": repository["forks_count"],
                "fork": repository["fork"],
                "archived": repository["archived"],
            })
        if len(batch) < 100:
            break
        page += 1
    return sorted(repositories, key=lambda repository: repository["name"].lower())


def contribution_query(connection=None):
    if connection:
        selection = f"""
            {connection}(first: 100, after: $after) {{
                nodes {{ isRestricted occurredAt {CONNECTIONS[connection]} }}
                pageInfo {{ hasNextPage endCursor }}
            }}
        """
        arguments = ", $after: String"
    else:
        arguments = ""
        selection = f"""
            commitContributionsByRepository(maxRepositories: 100) {{
                repository {{ {REPOSITORY_FIELDS} }}
                contributions(first: 100) {{
                    nodes {{ isRestricted occurredAt commitCount }}
                    pageInfo {{ hasNextPage }}
                }}
            }}
        """ + "\n".join(
            f"""{name}(first: 100) {{
                nodes {{ isRestricted occurredAt {fields} }}
                pageInfo {{ hasNextPage endCursor }}
            }}""" for name, fields in CONNECTIONS.items()
        )
    return f"""
        query($login: String!, $from: DateTime!, $to: DateTime!{arguments}) {{
            user(login: $login) {{
                contributionsCollection(from: $from, to: $to) {{ {selection} }}
            }}
        }}
    """


def contribution_repository(node, connection):
    if connection == "pullRequestContributions":
        return (node.get("pullRequest") or {}).get("repository")
    if connection == "issueContributions":
        return (node.get("issue") or {}).get("repository")
    return node.get("repository")


def collect_calendar(now):
    today = now.date()
    start = today - datetime.timedelta(days=364)
    daily = {str(start + datetime.timedelta(days=offset)): collections.Counter() for offset in range(365)}
    repositories = set()
    cursor_date = start

    def add(node, category, repository, count=1):
        if node.get("isRestricted") is not False or not public_repository(repository):
            return
        date = node["occurredAt"][:10]
        if date not in daily:
            raise RuntimeError("GitHub returned a contribution outside the requested dates")
        if not isinstance(count, int) or count < 1:
            raise RuntimeError("GitHub returned an invalid contribution count")
        daily[date][category] += count
        repositories.add(repository["nameWithOwner"])

    while cursor_date <= today:
        next_month = (cursor_date.replace(day=28) + datetime.timedelta(days=4)).replace(day=1)
        end_date = min(next_month - datetime.timedelta(days=1), today)
        variables = {
            "login": OWNER,
            "from": datetime.datetime.combine(cursor_date, datetime.time.min, UTC).isoformat(),
            "to": min(datetime.datetime.combine(end_date, datetime.time.max, UTC), now).isoformat(),
        }
        collection = graphql(contribution_query(), variables)
        commit_groups = collection["commitContributionsByRepository"]
        if len(commit_groups) >= 100:
            raise RuntimeError("Repository query reached its limit; narrow the date window")
        for group in commit_groups:
            if not public_repository(group["repository"]):
                continue
            contributions = group["contributions"]
            if contributions["pageInfo"]["hasNextPage"]:
                raise RuntimeError("Commit query was truncated; no assets were published")
            for node in contributions["nodes"]:
                add(node, "commits", group["repository"], node["commitCount"])
        for connection in CONNECTIONS:
            page = collection[connection]
            while True:
                category = {
                    "pullRequestContributions": "pull_requests",
                    "issueContributions": "issues",
                    "pullRequestReviewContributions": "reviews",
                    "repositoryContributions": "repositories",
                }[connection]
                for node in page["nodes"]:
                    if node.get("isRestricted") is False:
                        add(node, category, contribution_repository(node, connection))
                if not page["pageInfo"]["hasNextPage"]:
                    break
                page_variables = dict(variables, after=page["pageInfo"]["endCursor"])
                page = graphql(contribution_query(connection), page_variables)[connection]
        cursor_date = end_date + datetime.timedelta(days=1)

    positive = sorted(sum(counts.values()) for counts in daily.values() if counts)
    thresholds = [positive[min(len(positive) - 1, int((len(positive) - 1) * fraction))] for fraction in (0.25, 0.5, 0.75)] if positive else [0, 0, 0]
    origin = start - datetime.timedelta(days=(start.weekday() + 1) % 7)
    cells = []
    for date, categories in sorted(daily.items()):
        parsed_date = datetime.date.fromisoformat(date)
        count = sum(categories.values())
        level = 0 if not count else 1 + sum(count > threshold for threshold in thresholds)
        cells.append({
            "date": date,
            "count": count,
            "level": level,
            "x": (parsed_date - origin).days // 7,
            "y": (parsed_date.weekday() + 1) % 7,
            "categories": dict(sorted(categories.items())),
        })
    return {
        "from": str(start),
        "to": str(today),
        "total": sum(cell["count"] for cell in cells),
        "active_days": sum(cell["count"] > 0 for cell in cells),
        "categories": dict(sum((collections.Counter(cell["categories"]) for cell in cells), collections.Counter())),
        "public_repositories": sorted(repositories),
        "cells": cells,
    }


def svg_document(width, height, title, description, content, dark):
    background, border, foreground, muted, accent = ("#141619", "#30343B", "#F6F1E9", "#ADB1B9", "#FFB482") if dark else ("#FBF7F1", "#DED7CE", "#262A2D", "#63686D", "#9A451C")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title description">
<title id="title">{html.escape(title)}</title><desc id="description">{html.escape(description)}</desc>
<style>text{{font-family:-apple-system,BlinkMacSystemFont,Segoe UI,sans-serif;fill:{foreground}}}.muted{{fill:{muted}}}.accent{{fill:{accent}}}.mono{{font-family:ui-monospace,SFMono-Regular,Consolas,monospace;letter-spacing:1px}}</style>
<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="16" fill="{background}" stroke="{border}"/>
{content}
</svg>\n'''


def render_cards(data):
    metrics = data["statistics"]
    date = data["generated_on"]
    for dark in (False, True):
        theme = "dark" if dark else "light"
        content = '<text x="24" y="34" font-size="16" font-weight="600">Public GitHub</text>'
        values = [
            ("Repositories", metrics["public_repositories"]),
            ("Merged public PRs", metrics["merged_pull_requests"]),
            ("Stars · own projects", metrics["stars"]),
            ("Forks · own projects", metrics["forks"]),
        ]
        for index, (label, value) in enumerate(values):
            position_x = 24 + (index % 2) * 208
            position_y = 88 + (index // 2) * 77
            content += f'<text x="{position_x}" y="{position_y}" class="accent" font-size="36" font-weight="600" letter-spacing="-1">{value:,}</text><text class="muted" x="{position_x}" y="{position_y + 21}" font-size="12">{html.escape(label)}</text>'
        content += f'<text class="muted mono" x="24" y="220" font-size="10">GITHUB API / {date} UTC</text>'
        description = "; ".join(f"{value} {label}" for label, value in values)
        (OUTPUT / f"overview-{theme}.svg").write_text(svg_document(420, 242, "Pyrexus public GitHub statistics", description, content, dark), encoding="utf-8")
        content = '<text x="24" y="34" font-size="16" font-weight="600">Languages across projects</text>'
        languages = data["languages"]
        language_total = sum(languages.values())
        position_x = 24.0
        for language, count in languages.items():
            segment_width = 372 * count / max(language_total, 1)
            color = COLORS.get(language, ("#63686D", "#ADB1B9"))[int(dark)]
            content += f'<rect x="{position_x:.2f}" y="53" width="{segment_width:.2f}" height="8" fill="{color}"/>'
            position_x += segment_width
        for index, (language, count) in enumerate(languages.items()):
            position_x = 24 + (index % 2) * 208
            position_y = 92 + (index // 2) * 32
            color = COLORS.get(language, ("#63686D", "#ADB1B9"))[int(dark)]
            share = 100 * count / max(language_total, 1)
            content += f'<circle cx="{position_x + 4}" cy="{position_y - 4}" r="4" fill="{color}"/><text x="{position_x + 17}" y="{position_y}" font-size="12">{html.escape(language)} · {share:.0f}%</text>'
        content += f'<text class="muted" x="24" y="201" font-size="11">Primary language per repository · {language_total} projects</text><text class="muted mono" x="24" y="220" font-size="10">PUBLIC SOURCE / {date} UTC</text>'
        description = "; ".join(f"{language}: {count} repositories" for language, count in languages.items())
        (OUTPUT / f"languages-{theme}.svg").write_text(svg_document(420, 242, "Primary languages in Pyrexus public repositories", description, content, dark), encoding="utf-8")
        calendar = data["calendar"]
        palette = ["#1D2025", "#284943", "#39716A", "#63A79D", "#90D5CD"] if dark else ["#F1ECE5", "#D8E7DE", "#A3CBC0", "#5B9B8B", "#246C67"]
        content = f'<text x="24" y="32" font-size="16" font-weight="600">Public contributions</text><text class="muted" x="24" y="53" font-size="11">{calendar["total"]:,} contributions · {calendar["active_days"]} active days · {calendar["from"]} to {calendar["to"]}</text>'
        previous_month = None
        for cell in calendar["cells"]:
            position_x = 54 + cell["x"] * 15
            position_y = 84 + cell["y"] * 15
            month = cell["date"][:7]
            if month != previous_month and cell["x"] < 51:
                month_name = datetime.date.fromisoformat(cell["date"]).strftime("%b")
                content += f'<text class="muted" x="{position_x}" y="75" font-size="10">{month_name}</text>'
                previous_month = month
            content += f'<rect x="{position_x}" y="{position_y}" width="11" height="11" rx="2" fill="{palette[cell["level"]]}"><title>{cell["date"]}: {cell["count"]} public contributions</title></rect>'
        for weekday, label in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
            content += f'<text class="muted" x="24" y="{92 + weekday * 15}" font-size="9">{label}</text>'
        content += '<text class="muted" x="54" y="211" font-size="10">Verified public contributions only · color intensity uses public daily counts</text>'
        (OUTPUT / f"activity-{theme}.svg").write_text(svg_document(880, 230, "Pyrexus public contribution calendar", "A dated contribution grid built only from accessible public repositories.", content, dark), encoding="utf-8")


def write_statistics(data):
    stats = data["statistics"]
    calendar = data["calendar"]
    lines = [
        "# Public GitHub statistics", "",
        f"Updated **{data['generated_on']} UTC** from GitHub's REST and GraphQL APIs.", "",
        "| Metric | Count |", "| :--- | ---: |",
        f"| Public repositories owned by Pyrexus | {stats['public_repositories']} |",
        f"| Stars on owned public repositories | {stats['stars']} |",
        f"| Forks of owned public repositories | {stats['forks']} |",
        f"| Public authored pull requests, all time | {stats['pull_requests']} |",
        f"| Merged public authored pull requests, all time | {stats['merged_pull_requests']} |", "",
        "## Most-used primary languages", "",
        "Each public repository with a primary language contributes one observation. The profile repository is excluded. These percentages describe project distribution, not source-code byte shares or individual authorship.", "",
        "| Language | Public repositories | Share |", "| :--- | ---: | ---: |",
    ]
    language_total = sum(data["languages"].values())
    lines += [f"| {language} | {count} | {100 * count / max(language_total, 1):.1f}% |" for language, count in data["languages"].items()]
    lines += ["", "## Public contribution activity", "", f"Period: **{calendar['from']} through {calendar['to']}**, in UTC.", "", f"**{calendar['total']:,} public contributions** across **{calendar['active_days']} active days**.", "", "| Type | Count |", "| :--- | ---: |"]
    lines += [f"| {category.replace('_', ' ').title()} | {count} |" for category, count in sorted(calendar["categories"].items())]
    lines += ["", "## Methodology", "", "Repository metrics use the public user-repositories endpoint with an explicit public-visibility filter. PR counts use `author:Pyrexus is:pr is:public`, plus `is:merged` for merged PRs. Organization repository stars are not attributed to the profile owner.", "", "The calendar is rebuilt from GitHub's dated commit, pull-request, issue, review, and repository contribution records. A record is accepted only when `isRestricted` is false and its repository's `isPrivate` field is false. Restricted records and aggregate restricted counts are never stored. Commit counts come from GitHub's `commitCount`; other contribution records count once each. Monthly queries and connection pagination prevent silent truncation. GitHub determines contribution eligibility and attribution.", "", "The static graph and the snake share the same 365-day public-only data. Cell intensity uses quartiles of positive daily public counts. GitHub's combined profile calendar may differ. The generated assets are committed to this repository and remain available if an API request or workflow later fails.", "", "[Full public JSON](profile.json) · [Profile](../README.md) · [Maintenance](../docs/MAINTENANCE.md)", ""]
    (OUTPUT / "statistics.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    now = datetime.datetime.now(UTC)
    repositories = collect_repositories()
    languages = collections.Counter(repository["language"] for repository in repositories if repository["language"] and repository["name"].lower() != OWNER.lower())
    public_pr_query = f"author:{OWNER} is:pr is:public"
    pull_requests = api("search/issues?" + urllib.parse.urlencode({"q": public_pr_query, "per_page": 1}))["total_count"]
    merged_pull_requests = api("search/issues?" + urllib.parse.urlencode({"q": public_pr_query + " is:merged", "per_page": 1}))["total_count"]
    data = {
        "owner": OWNER,
        "generated_on": str(now.date()),
        "scope": "verified-public-repositories-only",
        "statistics": {
            "public_repositories": len(repositories),
            "stars": sum(repository["stars"] for repository in repositories),
            "forks": sum(repository["forks"] for repository in repositories),
            "pull_requests": pull_requests,
            "merged_pull_requests": merged_pull_requests,
        },
        "languages": dict(sorted(languages.items(), key=lambda pair: (-pair[1], pair[0]))),
        "repositories": repositories,
        "calendar": collect_calendar(now),
    }
    OUTPUT.mkdir(exist_ok=True)
    (OUTPUT / "profile.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    render_cards(data)
    write_statistics(data)
    print(f"Collected {len(repositories)} public repositories and {data['calendar']['total']} public contributions")


if __name__ == "__main__":
    main()
