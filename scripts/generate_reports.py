#!/usr/bin/env python3
"""Generate markdown reports for PRs to close and PRs to prioritize."""

import argparse
import json
from pathlib import Path


def generate_close_report(prs: list[dict], repo: str) -> str:
    """Generate markdown report for PRs to close."""
    lines = [
        "# PRs to Close",
        "",
        f"Repository: [{repo}](https://github.com/{repo})",
        "",
        f"Total: {len(prs)} PRs",
        "",
    ]

    if prs:
        lines.extend([
            "| PR | Title | Reason |",
            "|----|-------|--------|",
        ])
        for pr in prs:
            num = pr["number"]
            title = pr["title"].replace("|", "\\|")
            reason = pr.get("reason", "").replace("|", "\\|")
            link = f"[#{num}](https://github.com/{repo}/pull/{num})"
            lines.append(f"| {link} | {title} | {reason} |")
    else:
        lines.append("No PRs to close.")

    lines.append("")
    return "\n".join(lines)


def generate_priority_report(prs: list[dict], repo: str) -> str:
    """Generate markdown report for priority PRs."""
    lines = [
        "# Priority PRs for Review",
        "",
        f"Repository: [{repo}](https://github.com/{repo})",
        "",
        f"Total: {len(prs)} PRs (sorted by files changed)",
        "",
    ]

    if prs:
        lines.extend([
            "| PR | Title | Files | Commits | Fixes |",
            "|----|-------|-------|---------|-------|",
        ])
        for pr in prs:
            num = pr["number"]
            title = pr["title"].replace("|", "\\|")
            files = pr.get("files_changed", 0)
            commits = pr.get("commits", 0)
            fixes = ", ".join(f"#{n}" for n in pr.get("fixes_issues", []))
            link = f"[#{num}](https://github.com/{repo}/pull/{num})"
            lines.append(f"| {link} | {title} | {files} | {commits} | {fixes} |")
    else:
        lines.append("No priority PRs found.")

    lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Generate markdown PR reports")
    parser.add_argument("repo", help="Repository in 'owner/repo' format")
    parser.add_argument(
        "--close-input",
        default="prs_to_close.json",
        help="Input file for PRs to close (default: prs_to_close.json)",
    )
    parser.add_argument(
        "--priority-input",
        default="priority_prs.json",
        help="Input file for priority PRs (default: priority_prs.json)",
    )
    parser.add_argument(
        "--close-output",
        default="prs_to_close.md",
        help="Output markdown for PRs to close (default: prs_to_close.md)",
    )
    parser.add_argument(
        "--priority-output",
        default="priority_prs.md",
        help="Output markdown for priority PRs (default: priority_prs.md)",
    )
    args = parser.parse_args()

    # Generate close report
    close_path = Path(args.close_input)
    if close_path.exists():
        with open(close_path, encoding="utf-8") as f:
            close_prs = json.load(f)
        report = generate_close_report(close_prs, args.repo)
        with open(args.close_output, "w", encoding="utf-8") as f:
            f.write(report)
        print(f"Written {args.close_output} ({len(close_prs)} PRs)")
    else:
        print(f"Skipped: {close_path} not found")

    # Generate priority report
    priority_path = Path(args.priority_input)
    if priority_path.exists():
        with open(priority_path, encoding="utf-8") as f:
            priority_prs = json.load(f)
        report = generate_priority_report(priority_prs, args.repo)
        with open(args.priority_output, "w", encoding="utf-8") as f:
            f.write(report)
        print(f"Written {args.priority_output} ({len(priority_prs)} PRs)")
    else:
        print(f"Skipped: {priority_path} not found")


if __name__ == "__main__":
    main()
