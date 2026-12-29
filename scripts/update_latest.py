#!/usr/bin/env python3
"""Refresh the "Latest" line of README.md with the newest release. Stdlib only.

Usage: python3 scripts/update_latest.py
GITHUB_TOKEN is optional (raises the API rate limit). If any repo cannot be
read, the README is left untouched, so a bad run never writes a wrong line.
"""
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

README = Path(__file__).resolve().parent.parent / "README.md"
USER = "fgjcarlos"
REPOS = {"tessera": "Tessera", "nrcc": "NRCC", "mcm": "MCM", "lgb": "LGB", "nodered-mcp": "nodered-mcp"}
BLOCK = re.compile(r"(<!-- latest -->\n).*?(\n<!-- /latest -->)", re.S)


def latest_release(slug):
    """The repo's latest release, or None when it has none."""
    req = urllib.request.Request(f"https://api.github.com/repos/{USER}/{slug}/releases/latest",
                                 headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-readme"})
    if token := os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise


def line(name, release):
    day = dt.date.fromisoformat(release["published_at"][:10])
    return f'Latest: [{name} {release["tag_name"]}]({release["html_url"]}), {day.day} {day:%B} {day.year}'


def main():
    try:
        found = [(name, r) for slug, name in REPOS.items() if (r := latest_release(slug))]
    except (OSError, ValueError) as e:
        print(f"warn: {e}; README left as it is", file=sys.stderr)
        return
    if not found:
        return
    newest = max(found, key=lambda f: f[1]["published_at"])
    text = README.read_text()
    new, n = BLOCK.subn(lambda m: m[1] + line(*newest) + m[2], text)
    if n != 1:
        sys.exit("error: README.md needs exactly one <!-- latest --> block")
    if new != text:
        README.write_text(new)
    print(line(*newest))


if __name__ == "__main__":
    main()
