#!/usr/bin/env python3
"""Filter PRs that should be closed based on staleness and size criteria."""

import argparse
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path


def parse_iso_date(date_str: str | None) -> datetime | None:
    """Parse ISO 8601 date string to datetime."""
    if not date_str:
        return None
    return datetime.fromisoformat(date_str.replace("Z", "+00:00"))


def should_close_pr(pr: dict, stale_days: int = 3) -> tuple[bool, str]:
    """Determine if a PR should be closed and why.

    Returns (should_close, reason).
    """
    now = datetime.now(timezone.utc)
    last_commit = parse_iso_date(pr.get("last_commit_date"))
    is_stale = last_commit and (now - last_commit) > timedelta(days=stale_days)

    has_conflicts = pr.get("has_conflicts") == "CONFLICTING"
    has_failed_checks = pr.get("check_status") == "failure"
    commits = pr.get("commits", 0)
    files_changed = pr.get("files_changed", 0)

    # Criteria 1: Conflicts or failed checks with stale last commit
    if (has_conflicts or has_failed_checks) and is_stale:
        reasons = []
        if has_conflicts:
            reasons.append("merge conflicts")
        if has_failed_checks:
            reasons.append("failed checks")
        days_old = (now - last_commit).days if last_commit else "unknown"
        return True, f"{', '.join(reasons)}; last commit {days_old} days ago"

    # Criteria 2: Too many commits or files changed
    if commits > 20:
        return True, f"too many commits ({commits})"
    if files_changed > 100:
        return True, f"too many files changed ({files_changed})"

    return False, ""


def main():
    parser = argparse.ArgumentParser(description="Filter PRs that should be closed")
    parser.add_argument(
        "--input",
        "-i",
        default="pr_data.json",
        help="Input PR data file (default: pr_data.json)",
    )
    parser.add_argument(
        "--output",
        "-o",
        default="prs_to_close.json",
        help="Output file (default: prs_to_close.json)",
    )
    parser.add_argument(
        "--stale-days",
        type=int,
        default=3,
        help="Days since last commit to consider stale (default: 3)",
    )
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: {input_path} not found")
        return 1

    with open(input_path, encoding="utf-8") as f:
        prs = json.load(f)

    prs_to_close = []
    for pr in prs:
        should_close, reason = should_close_pr(pr, args.stale_days)
        if should_close:
            prs_to_close.append({
                "number": pr["number"],
                "title": pr["title"],
                "reason": reason,
            })

    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(prs_to_close, f, indent=2)

    print(f"Found {len(prs_to_close)} PRs to close (out of {len(prs)} total)")
    print(f"Written to {args.output}")

    for pr in prs_to_close:
        print(f"  #{pr['number']}: {pr['title'][:50]}... - {pr['reason']}")


if __name__ == "__main__":
    main()
