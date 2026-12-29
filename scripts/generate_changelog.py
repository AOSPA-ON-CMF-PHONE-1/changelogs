#!/usr/bin/env python3
#
# Copyright (C) 2026 Paranoid Android
#
# SPDX-License-Identifier: Apache-2.0
#

"""Automated organization-wide changelog generator for AOSPA-ON-CMF-PHONE-1.

Maintains both:
  1. AOSPA-ON-CMF-PHONE-1/changelogs (README.md, CHANGELOG.md, changelogs/*.md, state.json)
  2. AOSPA-ON-CMF-PHONE-1/.github/profile/README.md (## Latest Changes block via markers)
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import pathlib
import sys
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

ORG = os.environ.get("CHANGELOG_ORG", "AOSPA-ON-CMF-PHONE-1")
SELF_REPO = os.environ.get("CHANGELOG_SELF_REPO", "changelogs")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
FORCE_SNAPSHOT = os.environ.get("FORCE_SNAPSHOT", "false").lower() == "true"
COMMITS_PER_REPO = int(os.environ.get("COMMITS_PER_REPO", "25"))
PROFILE_COMMIT_LIMIT = int(os.environ.get("PROFILE_COMMIT_LIMIT", "10"))
API_ROOT = "https://api.github.com"

BOT_START_MARKER = "<!-- CHANGELOG_BOT:START -->"
BOT_END_MARKER = "<!-- CHANGELOG_BOT:END -->"
BOT_AUTHORS = {"github-actions[bot]", "github-actions"}

REPO_CATEGORIES: dict[str, tuple[str, str]] = {
    "android_device_nothing_Tetris": ("Device & Kernel", "Device tree (Nothing CMF Phone 1 / Tetris)"),
    "android_device_nothing_Tetris-kernel": ("Device & Kernel", "Prebuilt Linux 6.1 kernel & modules"),
    "android_kernel_device_modules_6.1_nothing_mt6878": ("Device & Kernel", "MT6878 kernel device modules"),
    "proprietary_vendor_nothing_Tetris": ("Device & Kernel", "Proprietary vendor blobs"),
    "proprietary_vendor_nothing_camera": ("Device & Kernel", "Nothing Camera prebuilt APK & HAL"),
    "android_hardware_mediatek": ("Hardware & HALs", "MediaTek HALs (Rust Power, Wi-Fi, USB, Thermal, Boot)"),
    "android_device_mediatek_sepolicy_vndr": ("Hardware & HALs", "MediaTek vendor SELinux policy"),
    "hardware_dolby": ("Hardware & HALs", "Dolby Atmos & Volume UI"),
    "hardware_lineage_compat": ("Hardware & HALs", "Lineage compatibility shims"),
    "external_wpa_supplicant_8": ("Hardware & HALs", "WPA supplicant & hostapd"),
    "android_external_tinycompress": ("Hardware & HALs", "tinycompress audio library"),
    "bootable_recovery": ("System & Recovery", "AOSPA recovery"),
    "android_vendor_aospa": ("System & Recovery", "AOSPA / Penguin OS vendor"),
    "build_soong": ("System & Recovery", "Soong build system"),
    "android_manifest": ("Manifest & Organization", "Local manifest & setup script"),
    ".github": ("Manifest & Organization", "Organization profile"),
}

CATEGORY_ORDER = [
    "Device & Kernel",
    "Hardware & HALs",
    "System & Recovery",
    "Manifest & Organization",
    "Other Repositories",
]


def gh_get(path: str, params: dict[str, Any] | None = None) -> Any:
    url = f"{API_ROOT}{path}"
    if params:
        url = f"{url}?{urllib.parse.urlencode(params)}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{ORG}-changelog-bot",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"GitHub API {exc.code} for {url}: {body[:300]}") from exc


def list_org_repos() -> list[dict[str, Any]]:
    repos: list[dict[str, Any]] = []
    page = 1
    while True:
        batch = gh_get(f"/orgs/{ORG}/repos", {"type": "public", "per_page": 100, "page": page})
        if not batch:
            break
        for repo in batch:
            if repo.get("archived") or repo.get("disabled"):
                continue
            if repo["name"] == SELF_REPO:
                continue
            repos.append(repo)
        if len(batch) < 100:
            break
        page += 1
    return sorted(repos, key=lambda r: r["name"].lower())


def list_repo_commits(repo_name: str, branch: str) -> list[dict[str, Any]]:
    try:
        raw = gh_get(
            f"/repos/{ORG}/{repo_name}/commits",
            {"sha": branch, "per_page": COMMITS_PER_REPO},
        )
    except RuntimeError as exc:
        if "409" in str(exc):
            return []
        raise
    commits: list[dict[str, Any]] = []
    for item in raw:
        commit = item.get("commit", {})
        author = commit.get("author") or {}
        committer = commit.get("committer") or {}
        author_name = author.get("name") or (item.get("author") or {}).get("login") or "unknown"
        author_login = (item.get("author") or {}).get("login") or ""
        # Ignore automated bot commits in .github so org-profile updates never self-loop
        if repo_name == ".github" and (
            author_name.lower() in BOT_AUTHORS or author_login.lower() in BOT_AUTHORS
        ):
            continue
        message = (commit.get("message") or "").strip()
        subject = message.splitlines()[0].strip() if message else "(no message)"
        iso_date = committer.get("date") or author.get("date") or ""
        commits.append(
            {
                "repo": repo_name,
                "branch": branch,
                "sha": item["sha"],
                "short_sha": item["sha"][:7],
                "url": item["html_url"],
                "subject": subject,
                "author": author_name,
                "date": iso_date,
                "day": iso_date[:10] if len(iso_date) >= 10 else "unknown",
            }
        )
    return commits


def escape_md(text: str) -> str:
    return text.replace("|", "\\|").replace("\r", "").replace("\n", " ").strip()


def render_commit_line(c: dict[str, Any]) -> str:
    return f"- [`{c['short_sha']}`]({c['url']}) {escape_md(c['subject'])} *({escape_md(c['author'])})*"


def render_grouped_commits(commits: list[dict[str, Any]]) -> list[str]:
    by_day: dict[str, dict[str, list[dict[str, Any]]]] = {}
    for c in sorted(commits, key=lambda x: (x["date"], x["repo"]), reverse=True):
        by_day.setdefault(c["day"], {}).setdefault(c["repo"], []).append(c)

    lines: list[str] = []
    for day in sorted(by_day.keys(), reverse=True):
        lines.append(f"## {day}")
        lines.append("")
        for repo in sorted(by_day[day].keys()):
            branch = by_day[day][repo][0]["branch"]
            lines.append(f"### [`{repo}`](https://github.com/{ORG}/{repo}) (`{branch}`)")
            lines.append("")
            for c in by_day[day][repo]:
                lines.append(render_commit_line(c))
            lines.append("")
    return lines


def render_org_profile_block(all_commits: list[dict[str, Any]]) -> str:
    recent = sorted(all_commits, key=lambda x: (x["date"], x["repo"]), reverse=True)[:PROFILE_COMMIT_LIMIT]
    lines = [
        "| Date | Repository | Commit | Change |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for c in recent:
        lines.append(
            f"| {c['day']} "
            f"| [`{c['repo']}`](https://github.com/{ORG}/{c['repo']}) "
            f"| [`{c['short_sha']}`]({c['url']}) "
            f"| {escape_md(c['subject'])} |"
        )
    lines.extend(
        [
            "",
            f"*Auto-updated by [`{ORG}/{SELF_REPO}`](https://github.com/{ORG}/{SELF_REPO}) bot · "
            f"[Full Changelog](https://github.com/{ORG}/{SELF_REPO}/blob/main/CHANGELOG.md) · "
            f"[Latest Batch](https://github.com/{ORG}/{SELF_REPO}/blob/main/changelogs/latest.md)*",
        ]
    )
    return "\n".join(lines)


def update_org_profile(profile_path: pathlib.Path, all_commits: list[dict[str, Any]]) -> bool:
    if not profile_path.is_file():
        raise FileNotFoundError(f"Org profile README not found: {profile_path}")
    original = profile_path.read_text(encoding="utf-8")
    start_idx = original.find(BOT_START_MARKER)
    end_idx = original.find(BOT_END_MARKER)
    if start_idx == -1 or end_idx == -1 or end_idx < start_idx:
        raise RuntimeError(
            f"Missing {BOT_START_MARKER} / {BOT_END_MARKER} markers in {profile_path}"
        )
    body = render_org_profile_block(all_commits)
    updated = (
        original[: start_idx + len(BOT_START_MARKER)]
        + "\n"
        + body
        + "\n"
        + original[end_idx:]
    )
    if updated == original:
        print(f"Org profile {profile_path} is already up to date.")
        return False
    profile_path.write_text(updated, encoding="utf-8")
    print(f"Updated org profile {profile_path} with latest {PROFILE_COMMIT_LIMIT} commits.")
    return True


def load_state(path: pathlib.Path) -> dict[str, str]:
    if not path.is_file():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data.get("latest_commits", {}) if isinstance(data, dict) else {}
    except Exception:
        return {}


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate AOSPA-ON-CMF-PHONE-1 changelogs.")
    parser.add_argument(
        "--org-profile",
        type=pathlib.Path,
        default=None,
        help="Path to .github/profile/README.md to update alongside changelogs.",
    )
    parser.add_argument(
        "--org-profile-only",
        type=pathlib.Path,
        default=None,
        help="Only update the specified .github/profile/README.md and exit.",
    )
    args = parser.parse_args()

    repos = list_org_repos()
    all_commits: list[dict[str, Any]] = []
    latest_by_repo: dict[str, dict[str, Any]] = {}
    new_state: dict[str, str] = {}

    for repo in repos:
        name = repo["name"]
        branch = repo.get("default_branch") or "calcite"
        commits = list_repo_commits(name, branch)
        if not commits:
            continue
        latest_by_repo[name] = commits[0]
        new_state[name] = commits[0]["sha"]
        all_commits.extend(commits)

    if args.org_profile_only is not None:
        update_org_profile(args.org_profile_only, all_commits)
        return 0

    root = pathlib.Path(__file__).resolve().parent.parent
    changelogs_dir = root / "changelogs"
    changelogs_dir.mkdir(parents=True, exist_ok=True)
    state_path = root / "state.json"
    prev_state = load_state(state_path)

    new_commits: list[dict[str, Any]] = []
    for repo in repos:
        name = repo["name"]
        prev_sha = prev_state.get(name)
        repo_commits = [c for c in all_commits if c["repo"] == name]
        for c in repo_commits:
            if prev_sha and c["sha"] == prev_sha:
                break
            new_commits.append(c)

    if args.org_profile is not None:
        update_org_profile(args.org_profile, all_commits)

    now_utc = dt.datetime.now(dt.timezone.utc)
    today_str = now_utc.strftime("%Y-%m-%d")
    has_changes = (new_state != prev_state) or not (root / "CHANGELOG.md").exists()

    if not has_changes and not FORCE_SNAPSHOT:
        print("No new commits across organization; leaving changelog files unchanged.")
        return 0

    changelog_lines = [
        f"# {ORG} — Organization Changelog",
        "",
        "Automatically maintained by the GitHub Actions changelog bot across all repositories in "
        f"[`{ORG}`](https://github.com/{ORG}).",
        "",
        f"Tracking **{len(latest_by_repo)}** active repositories (up to {COMMITS_PER_REPO} recent commits each).",
        "",
    ]
    changelog_lines.extend(render_grouped_commits(all_commits))
    changelog_lines.extend(
        [
            "## Copyright",
            "",
            "```",
            "Copyright (C) 2026 Paranoid Android",
            "",
            "SPDX-License-Identifier: Apache-2.0",
            "```",
            "",
        ]
    )
    (root / "CHANGELOG.md").write_text("\n".join(changelog_lines), encoding="utf-8")

    snapshot_commits = (
        new_commits
        if new_commits
        else sorted(all_commits, key=lambda x: x["date"], reverse=True)[:30]
    )
    latest_lines = [
        f"# Latest Changes ({today_str})",
        "",
        f"Commits collected across [`{ORG}`](https://github.com/{ORG}): **{len(snapshot_commits)}** commit(s).",
        "",
    ]
    latest_lines.extend(render_grouped_commits(snapshot_commits))
    latest_text = "\n".join(latest_lines)
    (changelogs_dir / "latest.md").write_text(latest_text, encoding="utf-8")
    (changelogs_dir / f"{today_str}.md").write_text(latest_text, encoding="utf-8")

    daily_files = sorted(
        [p.name for p in changelogs_dir.glob("????-??-??.md")],
        reverse=True,
    )

    readme_lines = [
        f"# {ORG} Changelogs",
        "",
        f"[![Update Changelogs](https://github.com/{ORG}/{SELF_REPO}/actions/workflows/update-changelog.yml/badge.svg)]"
        f"(https://github.com/{ORG}/{SELF_REPO}/actions/workflows/update-changelog.yml)",
        "",
        "Automated organization-wide changelog hub for **AOSPA / Penguin OS on Nothing CMF Phone 1 (`Tetris`, MT6878)**.",
        f"Managed by a single `github-actions[bot]` codebase controlling both [`{ORG}/{SELF_REPO}`](https://github.com/{ORG}/{SELF_REPO}) "
        f"and the organization home page [`{ORG}/.github`](https://github.com/{ORG}/.github).",
        "",
        "## Quick Links",
        "",
        "- [Full Organization Changelog (`CHANGELOG.md`)](CHANGELOG.md)",
        "- [Latest Update (`changelogs/latest.md`)](changelogs/latest.md)",
        f"- [Organization Home Page](https://github.com/{ORG})",
        "",
        "## Repository Status",
        "",
    ]

    by_category: dict[str, list[str]] = {cat: [] for cat in CATEGORY_ORDER}
    for name in sorted(latest_by_repo.keys(), key=str.lower):
        cat, _ = REPO_CATEGORIES.get(name, ("Other Repositories", ""))
        by_category.setdefault(cat, []).append(name)

    for cat in CATEGORY_ORDER:
        names = by_category.get(cat, [])
        if not names:
            continue
        readme_lines.append(f"### {cat}")
        readme_lines.append("")
        readme_lines.append("| Repository | Branch | Latest Commit | Date | Summary |")
        readme_lines.append("| :--- | :--- | :--- | :--- | :--- |")
        for name in names:
            c = latest_by_repo[name]
            readme_lines.append(
                f"| [`{name}`](https://github.com/{ORG}/{name}) "
                f"| `{c['branch']}` "
                f"| [`{c['short_sha']}`]({c['url']}) "
                f"| {c['day']} "
                f"| {escape_md(c['subject'])} |"
            )
        readme_lines.append("")

    if daily_files:
        readme_lines.append("## Dated Snapshots")
        readme_lines.append("")
        for fname in daily_files[:30]:
            label = fname.removesuffix(".md")
            readme_lines.append(f"- [{label}](changelogs/{fname})")
        readme_lines.append("")

    readme_lines.extend(
        [
            "## How the Bot Works",
            "",
            "- Changelogs workflow: [`.github/workflows/update-changelog.yml`](.github/workflows/update-changelog.yml)",
            "- Org home page reusable workflow: [`.github/workflows/sync-org-profile.yml`](.github/workflows/sync-org-profile.yml)",
            "- Generator: [`scripts/generate_changelog.py`](scripts/generate_changelog.py)",
            f"- Polls all public repositories in `{ORG}` every 30 minutes (off-peak `:17` / `:47` UTC), updates `CHANGELOG.md`, `README.md`, `changelogs/latest.md`, and dated snapshots in this repository, and keeps the **Latest Changes** table on the [`{ORG}`](https://github.com/{ORG}) home page synced automatically via `github-actions[bot]`.",
            "- Zero PATs or manual secrets required (uses GitHub's native short-lived `GITHUB_TOKEN`).",
            "",
            "## Copyright",
            "",
            "```",
            "Copyright (C) 2026 Paranoid Android",
            "",
            "SPDX-License-Identifier: Apache-2.0",
            "```",
            "",
        ]
    )
    (root / "README.md").write_text("\n".join(readme_lines), encoding="utf-8")

    state_payload = {
        "org": ORG,
        "latest_commits": dict(sorted(new_state.items())),
    }
    state_path.write_text(json.dumps(state_payload, indent=2) + "\n", encoding="utf-8")
    print(f"Generated changelogs across {len(latest_by_repo)} repos ({len(snapshot_commits)} new/snapshot commits).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
