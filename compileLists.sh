#!/bin/sh

python scripts/github_metadata.py openclaw/openclaw --output partials/openclaw.json --data-dir partials --refresh --token $1

python scripts/filter_pr.py --input partials/pr_data.json --output partials/prs_to_close.json --stale-days 3

python scripts/prioritize.py --input partials/pr_data.json --output partials/priority_prs.json

python scripts/generate_reports.py openclaw/openclaw \
	--close-input partials/prs_to_close.json \
	--priority-input partials/priority_prs.json \
	--close-output prs_to_close.md \
	--priority-output priority_prs.md
