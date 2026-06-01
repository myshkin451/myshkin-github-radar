#!/usr/bin/env python3
"""Small GitHub API radar for public profile signals."""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from datetime import datetime, timezone


API_ROOT = "https://api.github.com"


def github_get(path: str):
    token = os.environ.get("GITHUB_TOKEN")
    request = urllib.request.Request(f"{API_ROOT}{path}")
    request.add_header("Accept", "application/vnd.github+json")
    request.add_header("X-GitHub-Api-Version", "2022-11-28")
    if token:
        request.add_header("Authorization", f"Bearer {token}")

    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            payload = response.read().decode("utf-8")
            return json.loads(payload)
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise SystemExit(f"GitHub API error {exc.code}: {detail}") from exc


def list_public_repos(username: str) -> list[dict]:
    repos: list[dict] = []
    page = 1
    while page <= 4:
        query = urllib.parse.urlencode(
            {
                "per_page": 100,
                "page": page,
                "sort": "updated",
                "direction": "desc",
            }
        )
        batch = github_get(f"/users/{username}/repos?{query}")
        if not batch:
            break
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    return repos


def render(username: str) -> str:
    user = github_get(f"/users/{username}")
    repos = list_public_repos(username)
    languages = Counter(repo.get("language") for repo in repos if repo.get("language"))
    recent = sorted(repos, key=lambda repo: repo.get("pushed_at") or "", reverse=True)[:8]
    total_stars = sum(repo.get("stargazers_count", 0) for repo in repos)

    lines = [
        f"# GitHub Radar: {username}",
        "",
        f"Generated: {datetime.now(timezone.utc).isoformat(timespec='seconds')}",
        "",
        "## Profile",
        "",
        f"- Name: {user.get('name') or username}",
        f"- Bio: {user.get('bio') or '(empty)'}",
        f"- Blog: {user.get('blog') or '(empty)'}",
        f"- Public repos: {user.get('public_repos')}",
        f"- Followers: {user.get('followers')}",
        f"- Following: {user.get('following')}",
        f"- Total public stars: {total_stars}",
        "",
        "## Language Signals",
        "",
    ]

    if languages:
        for language, count in languages.most_common(8):
            lines.append(f"- {language}: {count}")
    else:
        lines.append("- No language metadata found.")

    lines.extend(["", "## Recent Public Repositories", ""])
    if recent:
        for repo in recent:
            description = repo.get("description") or "(no description)"
            lines.append(
                f"- [{repo['name']}]({repo['html_url']}): {description} "
                f"({repo.get('language') or 'unknown'}, "
                f"{repo.get('stargazers_count', 0)} stars)"
            )
    else:
        lines.append("- No repositories found.")

    return "\n".join(lines) + "\n"


def main(argv: list[str]) -> int:
    username = argv[1] if len(argv) > 1 else "myshkin451"
    print(render(username))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
