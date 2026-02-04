# GitHub PR Triage Tools

Tools to fetch, filter, and prioritize GitHub pull requests for faster triage.

## Setup

```bash
pip install aiohttp
export GITHUB_TOKEN=your_token_here
```

## Usage

### 1. Fetch PR Data

Fetch all open (non-draft) PRs from a repository:

```bash
python github_metadata.py openclaw/openclaw --token $GITHUB_TOKEN
```

This creates two cache files:
- `pr_list.json` - list of open PR numbers
- `pr_data.json` - detailed PR metadata

The fetch is incremental. If interrupted, re-run to continue where it left off.

**Options:**
```bash
# Store cache in a specific directory
python github_metadata.py openclaw/openclaw --token $GITHUB_TOKEN --data-dir ./cache

# Force refresh the PR list
python github_metadata.py openclaw/openclaw --token $GITHUB_TOKEN --refresh

# Output final result to a file
python github_metadata.py openclaw/openclaw --token $GITHUB_TOKEN -o result.json
```

### 2. Find PRs to Close

Identify PRs that should be closed based on staleness or size:

```bash
python filter_pr.py
```

**Closing criteria:**
- Has merge conflicts or failed checks, and last commit > 3 days old
- More than 20 commits
- More than 100 files changed

**Output:** `prs_to_close.json`

**Options:**
```bash
python filter_pr.py --input pr_data.json --output prs_to_close.json --stale-days 7
```

### 3. Prioritize PRs for Review

Find high-quality PRs that should be reviewed first:

```bash
python prioritize.py
```

**Priority criteria:**
- Mergeable (no conflicts)
- References an issue (contains "Fixes #123")

Results are sorted by files changed (smallest first).

**Output:** `priority_prs.json`

**Options:**

```bash
python prioritize.py --input pr_data.json --output priority_prs.json
```

### 4. Generate Markdown Reports

Generate markdown files with PR tables and links:

```bash
python generate_reports.py openclaw/openclaw
```

**Outputs:**

- `prs_to_close.md` - table of PRs to close with links
- `priority_prs.md` - table of priority PRs with links

**Options:**

```bash
python generate_reports.py openclaw/openclaw \
  --close-input prs_to_close.json \
  --priority-input priority_prs.json \
  --close-output prs_to_close.md \
  --priority-output priority_prs.md
```

## Example Workflow

```bash
# Fetch all PR data
python github_metadata.py openclaw/openclaw --token $GITHUB_TOKEN

# Find PRs to close
python filter_pr.py

# Find priority PRs to review
python prioritize.py

# Generate markdown reports
python generate_reports.py openclaw/openclaw
```
