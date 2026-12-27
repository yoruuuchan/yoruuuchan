#!/usr/bin/env python3
"""Update public merged external PR and project counts in both profile READMEs."""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

USERNAME = "yoruuuchan"
ROOT = Path(__file__).resolve().parent.parent
QUERY = f"is:pr is:merged author:{USERNAME} -user:{USERNAME}"
LIVE_SEARCH_URL = (
    "https://github.com/search?q="
    f"is%3Apr+is%3Amerged+author%3A{USERNAME}+-user%3A{USERNAME}&type=pullrequests"
)

SMALL_WORDS = {
    1: "One",
    2: "Two",
    3: "Three",
    4: "Four",
    5: "Five",
    6: "Six",
    7: "Seven",
    8: "Eight",
    9: "Nine",
}


def fetch_page(page: int, token: str | None) -> dict:
    params = urllib.parse.urlencode({"q": QUERY, "per_page": 100, "page": page})
    url = f"https://api.github.com/search/issues?{params}"
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": f"{USERNAME}-profile-updater",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        if token and exc.code == 403:
            # Fall back to public unauthenticated search if a scoped token cannot search globally.
            return fetch_page(page, token=None)
        raise


def fetch_counts() -> tuple[int, int]:
    token = os.environ.get("GITHUB_TOKEN") or None
    first = fetch_page(1, token)
    if first.get("incomplete_results"):
        raise RuntimeError("GitHub Search API returned incomplete_results=true; skipping update.")

    total_count = int(first["total_count"])
    if total_count <= 0:
        raise RuntimeError(f"Unexpected total_count={total_count}; refusing to overwrite README.")

    items = list(first.get("items", []))
    total_pages = min((total_count + 99) // 100, 10)
    for page in range(2, total_pages + 1):
        data = fetch_page(page, token)
        if data.get("incomplete_results"):
            raise RuntimeError(f"Incomplete search results on page {page}; skipping update.")
        items.extend(data.get("items", []))

    if total_count <= 1000 and len(items) < total_count:
        raise RuntimeError(f"Expected {total_count} items but received {len(items)}; skipping update.")

    repos = {
        item["repository_url"].split("/repos/", 1)[-1]
        for item in items
        if item.get("repository_url")
    }
    if not repos:
        raise RuntimeError("No repositories found in merged PR results; skipping update.")

    return total_count, len(repos)


def replace_exact(text: str, pattern: str, replacement: str, label: str) -> str:
    updated, count = re.subn(pattern, replacement, text, flags=re.MULTILINE)
    if count != 1:
        raise RuntimeError(f"Expected 1 match for {label}, found {count}.")
    return updated


def update_file(path: Path, transforms: list[tuple[str, str, str]]) -> bool:
    original = path.read_text(encoding="utf-8")
    updated = original
    for pattern, replacement, label in transforms:
        updated = replace_exact(updated, pattern, replacement, f"{path.name}:{label}")
    if updated == original:
        return False
    path.write_bytes(updated.encode("utf-8"))
    return True


def main() -> int:
    pr_count, repo_count = fetch_counts()
    en_repo_word = SMALL_WORDS.get(repo_count, str(repo_count))

    url_pattern = (
        r"https://github\.com/search\?q="
        rf"is%3Apr\+is%3Amerged\+author%3A{USERNAME}\+-user%3A{USERNAME}"
        r"[^)]*&type=pullrequests"
    )

    en_changed = update_file(
        ROOT / "README.md",
        [
            (
                rf"\[\d+ merged PRs\]\({url_pattern}\)",
                f"[{pr_count} merged PRs]({LIVE_SEARCH_URL})",
                "pr_link",
            ),
            (
                r"^(?:One|Two|Three|Four|Five|Six|Seven|Eight|Nine|\d+) open source projects have merged my contributions\.",
                f"{en_repo_word} open source projects have merged my contributions.",
                "repo_count",
            ),
        ],
    )

    zh_changed = update_file(
        ROOT / "README.zh-CN.md",
        [
            (
                rf"\[\d+ 个 PR 已合并\]\({url_pattern}\)",
                f"[{pr_count} 个 PR 已合并]({LIVE_SEARCH_URL})",
                "pr_link",
            ),
            (
                r"^\d+ 个开源项目合并过我的修改。",
                f"{repo_count} 个开源项目合并过我的修改。",
                "repo_count",
            ),
        ],
    )

    print(
        f"Verified {pr_count} merged PRs across {repo_count} external repos "
        f"(README.md changed={en_changed}, README.zh-CN.md changed={zh_changed})."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
