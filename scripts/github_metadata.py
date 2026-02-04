#!/usr/bin/env python3
"""Fetch GitHub repository pull requests metadata using GraphQL."""

import argparse
import asyncio
import json
from pathlib import Path

import aiohttp

GRAPHQL_URL = "https://api.github.com/graphql"

# Query to fetch list of open, non-draft PR numbers
PR_LIST_QUERY = """
query($owner: String!, $repo: String!, $cursor: String) {
  repository(owner: $owner, name: $repo) {
    pullRequests(states: OPEN, first: 100, after: $cursor) {
      pageInfo {
        hasNextPage
        endCursor
      }
      nodes {
        number
        isDraft
      }
    }
  }
}
"""

# Query to fetch detailed PR data
PR_DETAILS_QUERY = """
query($owner: String!, $repo: String!, $number: Int!) {
  repository(owner: $owner, name: $repo) {
    pullRequest(number: $number) {
      number
      title
      body
      state
      createdAt
      updatedAt
      changedFiles
      mergeable
      commits(last: 1) {
        totalCount
        nodes {
          commit {
            committedDate
          }
        }
      }
      statusCheckRollup {
        state
      }
    }
  }
}
"""


async def graphql_request(
    session: aiohttp.ClientSession, query: str, variables: dict
) -> dict:
    """Execute a GraphQL request."""
    payload = {"query": query, "variables": variables}
    async with session.post(GRAPHQL_URL, json=payload) as response:
        response.raise_for_status()
        result = await response.json()
        if "errors" in result:
            raise Exception(f"GraphQL error: {result['errors']}")
        return result["data"]


async def fetch_open_pr_list(
    session: aiohttp.ClientSession, owner: str, repo: str
) -> list[int]:
    """Fetch list of open, non-draft PR numbers."""
    pr_numbers = []
    cursor = None

    while True:
        variables = {"owner": owner, "repo": repo, "cursor": cursor}
        data = await graphql_request(session, PR_LIST_QUERY, variables)

        prs = data["repository"]["pullRequests"]
        for node in prs["nodes"]:
            if not node["isDraft"]:
                pr_numbers.append(node["number"])

        if not prs["pageInfo"]["hasNextPage"]:
            break
        cursor = prs["pageInfo"]["endCursor"]

    return pr_numbers


async def fetch_pr_details(
    session: aiohttp.ClientSession, owner: str, repo: str, pr_number: int
) -> dict:
    """Fetch detailed data for a single PR."""
    variables = {"owner": owner, "repo": repo, "number": pr_number}
    data = await graphql_request(session, PR_DETAILS_QUERY, variables)

    pr = data["repository"]["pullRequest"]

    # Get last commit date from the commits query
    last_commit_date = None
    if pr["commits"]["nodes"]:
        last_commit_date = pr["commits"]["nodes"][0]["commit"]["committedDate"]

    # Map mergeable state to has_conflicts boolean
    has_conflicts = pr.get("mergeable")

    return {
        "number": pr["number"],
        "title": pr["title"],
        "body": pr["body"] or "",
        "state": pr["state"].lower(),
        "created_at": pr["createdAt"],
        "updated_at": pr["updatedAt"],
        "files_changed": pr["changedFiles"],
        "commits": pr["commits"]["totalCount"],
        "check_status": (
            pr["statusCheckRollup"]["state"].lower()
            if pr["statusCheckRollup"]
            else "unknown"
        ),
        "has_conflicts": has_conflicts,
        "last_commit_date": last_commit_date,
    }


def load_pr_list(path: Path) -> list[int] | None:
    """Load PR list from file if it exists."""
    if path.exists():
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return None


def save_pr_list(path: Path, pr_numbers: list[int]) -> None:
    """Save PR list to file."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(pr_numbers, f, indent=2)


def load_pr_data(path: Path) -> dict[int, dict]:
    """Load fetched PR data from file if it exists."""
    if path.exists():
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
            return {pr["number"]: pr for pr in data}
    return {}


def save_pr_data(path: Path, pr_data: dict[int, dict]) -> None:
    """Save PR data to file."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(list(pr_data.values()), f, indent=2)


async def fetch_repo_prs(
    owner: str,
    repo: str,
    token: str,
    data_dir: Path,
    refresh_list: bool = False,
) -> list[dict]:
    """Fetch all open PR metadata with incremental progress.

    Phase 1: Fetch or load the master list of open PR numbers
    Phase 2: Fetch details for each PR not already fetched
    """
    list_file = data_dir / "pr_list.json"
    data_file = data_dir / "pr_data.json"

    headers = {"Authorization": f"Bearer {token}"}

    async with aiohttp.ClientSession(headers=headers) as session:
        # Phase 1: Get or refresh the PR list
        pr_numbers = None if refresh_list else load_pr_list(list_file)

        if pr_numbers is None:
            print(f"Fetching PR list from {owner}/{repo}...", flush=True)
            pr_numbers = await fetch_open_pr_list(session, owner, repo)
            save_pr_list(list_file, pr_numbers)
            print(f"Found {len(pr_numbers)} open PRs", flush=True)
        else:
            print(f"Loaded {len(pr_numbers)} PRs from cache", flush=True)

        # Phase 2: Fetch details for PRs not yet fetched
        pr_data = load_pr_data(data_file)
        fetched_numbers = set(pr_data.keys())
        pending_numbers = [n for n in pr_numbers if n not in fetched_numbers]

        if pending_numbers:
            print(f"Fetching details for {len(pending_numbers)} PRs...", flush=True)

        for i, pr_number in enumerate(pending_numbers, 1):
            print(f"  [{i}/{len(pending_numbers)}] PR #{pr_number}", flush=True)
            details = await fetch_pr_details(session, owner, repo, pr_number)
            pr_data[pr_number] = details
            save_pr_data(data_file, pr_data)

    # Return in original order
    return [pr_data[n] for n in pr_numbers if n in pr_data]


def main():
    parser = argparse.ArgumentParser(description="Fetch GitHub PR metadata")
    parser.add_argument("repo", help="Repository in 'owner/repo' format")
    parser.add_argument("--token", required=True, help="GitHub token")
    parser.add_argument(
        "--data-dir",
        default=".",
        help="Directory for cache files (default: current dir)",
    )
    parser.add_argument(
        "--refresh",
        action="store_true",
        help="Refresh the PR list (re-fetch from API)",
    )
    parser.add_argument("--output", "-o", help="Output JSON file (default: stdout)")
    args = parser.parse_args()

    owner, repo = args.repo.split("/")
    data_dir = Path(args.data_dir)
    data_dir.mkdir(parents=True, exist_ok=True)

    prs = asyncio.run(fetch_repo_prs(owner, repo, args.token, data_dir, args.refresh))

    result = {
        "repository": f"{owner}/{repo}",
        "pull_requests": prs,
        "summary": {
            "total_open_prs": len(prs),
        },
    }

    output = json.dumps(result, indent=2)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"Written to {args.output}")
    else:
        print(output)


if __name__ == "__main__":
    main()
