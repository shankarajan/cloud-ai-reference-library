"""Rebuild the list in README.md and the release digest in UPDATES.md.

Usage: python3 tools/update.py            query GitHub, then write both files
       python3 tools/update.py --offline  rebuild README.md only
"""

import csv
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

DAYS = 7
MOST_PER_PROJECT = 3
START, END = "<!-- list:start -->", "<!-- list:end -->"


def load(path="catalog.csv"):
    with open(path, newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    names = [row["repository"].lower() for row in rows]
    if len(names) != len(set(names)):
        raise SystemExit("catalog.csv lists a repository twice")
    return rows


def by_area(rows):
    groups = {}
    for row in rows:
        groups.setdefault(row["area"], []).append(row)
    return groups


def build_readme(text, rows):
    parts = []
    for area, group in by_area(rows).items():
        lines = [f"### {area}", ""]
        for row in group:
            name = row["repository"]
            lines.append(f"- [{name}](https://github.com/{name}): {row['description']}")
        parts.append("\n".join(lines))
    before, rest = text.split(START, 1)
    _, after = rest.split(END, 1)
    return before + START + "\n" + "\n\n".join(parts) + "\n" + END + after


def github(path):
    """Return parsed JSON, or None when the repository does not exist."""
    headers = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    request = urllib.request.Request("https://api.github.com/repos/" + path, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return None
        raise


def collect(rows, now, fetch=github):
    """Return recent stable releases, and repositories that need attention."""
    cutoff = now - timedelta(days=DAYS)
    releases, problems = [], []
    for row in rows:
        name = row["repository"]
        details = fetch(name)
        if details is None:
            problems.append((name, "no longer available"))
            continue
        if details["archived"]:
            problems.append((name, "archived by its owner"))
        if details["full_name"].lower() != name.lower():
            problems.append((name, f"moved to {details['full_name']}"))
        found = 0
        for release in fetch(name + "/releases?per_page=20") or []:
            tag = release["tag_name"]
            if release["draft"] or release["prerelease"] or not release["published_at"]:
                continue
            published = datetime.fromisoformat(release["published_at"].replace("Z", "+00:00"))
            # Tags are written by other people, so accept only plain characters.
            if published < cutoff or not re.fullmatch(r"[\w./@+-]{1,80}", tag):
                continue
            releases.append((published, row["area"], name, tag))
            found += 1
            if found == MOST_PER_PROJECT:
                break
    return sorted(releases, reverse=True), problems


def build_updates(rows, releases, problems, now):
    lines = [
        "# What is new", "",
        f"Stable releases from the last {DAYS} days, for the {len(rows)} projects in this library.",
        "This page is rebuilt every day from GitHub's release data.", "",
        f"**Last checked:** {now:%Y-%m-%d %H:%M} UTC", "",
    ]
    for area in by_area(rows):
        group = [item for item in releases if item[1] == area]
        if group:
            lines += [f"## {area}", "", "| Date | Project | Release |", "|---|---|---|"]
            for published, _, name, tag in group:
                link = f"https://github.com/{name}/releases"
                lines.append(
                    f"| {published:%Y-%m-%d} | [{name}](https://github.com/{name}) | [`{tag}`]({link}) |"
                )
            lines.append("")
    if not releases:
        lines += ["No stable releases in this period.", ""]
    if problems:
        lines += ["## Needs attention", ""]
        lines += [f"- [{name}](https://github.com/{name}): {reason}" for name, reason in problems]
        lines.append("")
    lines.append("Read a project's own release notes before you upgrade.")
    return "\n".join(lines) + "\n"


def main(argv):
    rows = load()
    readme = Path("README.md")
    readme.write_text(build_readme(readme.read_text(encoding="utf-8"), rows), encoding="utf-8")
    if "--offline" not in argv:
        now = datetime.now(timezone.utc)
        releases, problems = collect(rows, now)
        Path("UPDATES.md").write_text(
            build_updates(rows, releases, problems, now), encoding="utf-8"
        )
        print(f"{len(rows)} projects, {len(releases)} releases, {len(problems)} need attention")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
