#!/usr/bin/env python3
"""Prioritize PRs for faster review based on quality criteria."""

import argparse
import json
import re
from pathlib import Path

FIXES_PATTERN = re.compile(r"(?:fix|fixes|fixes for|fix for)\s+#(\d+)", re.IGNORECASE)


def extract_fixed_issues(body: str) -> list[int]:
    """Extract issue numbers from 'Fixes #123' patterns in PR body."""
    return [int(m.group(1)) for m in FIXES_PATTERN.finditer(body)]


def is_priority_pr(pr: dict) -> tuple[bool, list[int]]:
    """Check if PR meets priority criteria.

    Returns (is_priority, list_of_fixed_issues).
    """
    # Must be mergeable (not conflicting, not unknown)
    mergeable = pr.get("has_conflicts")
    if mergeable != "MERGEABLE":
        return False, []

    # Checks must pass
    # check_status = pr.get("check_status", "unknown")
    # if check_status != "success":
    #     return False, []

    # Must reference a fixed issue
    body = pr.get("body", "")
    fixed_issues = extract_fixed_issues(body)
    if not fixed_issues:
        return False, []

    return True, fixed_issues


def main():
    parser = argparse.ArgumentParser(description="Prioritize PRs for review")
    parser.add_argument(
        "--input",
        "-i",
        default="pr_data.json",
        help="Input PR data file (default: pr_data.json)",
    )
    parser.add_argument(
        "--output",
        "-o",
        default="priority_prs.json",
        help="Output file (default: priority_prs.json)",
    )
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: {input_path} not found")
        return 1

    with open(input_path, encoding="utf-8") as f:
        prs = json.load(f)

    priority_prs = []
    for pr in prs:
        is_priority, fixed_issues = is_priority_pr(pr)
        if is_priority:
            priority_prs.append(
                {
                    "number": pr["number"],
                    "title": pr["title"],
                    "files_changed": pr.get("files_changed", 0),
                    "commits": pr.get("commits", 0),
                    "fixes_issues": fixed_issues,
                }
            )

    # Sort by files changed (fewer files = higher priority)
    priority_prs.sort(key=lambda p: p["files_changed"])

    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(priority_prs, f, indent=2)

    print(f"Found {len(priority_prs)} priority PRs (out of {len(prs)} total)")
    print(f"Written to {args.output}")
    print()
    print("Priority PRs (sorted by files changed):")
    for i, pr in enumerate(priority_prs, 1):
        issues = ", ".join(f"#{n}" for n in pr["fixes_issues"])
        print(f"  {i}. #{pr['number']}: {pr['title'][:40]}...")
        print(
            f"     {pr['files_changed']} files, {pr['commits']} commits, fixes {issues}"
        )


if __name__ == "__main__":
    main()
