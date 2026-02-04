# Priority PRs for Review

Repository: [openclaw/openclaw](https://github.com/openclaw/openclaw)

Total: 47 PRs (sorted by files changed)

| PR | Title | Files | Commits | Fixes |
|----|-------|-------|---------|-------|
| [#3607](https://github.com/openclaw/openclaw/pull/3607) | fix: Auto-expire auth profile cooldowns when timestamp expires | 1 | 1 | #3604 |
| [#5112](https://github.com/openclaw/openclaw/pull/5112) | fix(nextcloud-talk): sign message content instead of JSON body | 1 | 1 | #5111 |
| [#6400](https://github.com/openclaw/openclaw/pull/6400) | fix: set correct mode for Anthropic OAuth auth (#2697) | 1 | 1 | #2697 |
| [#6454](https://github.com/openclaw/openclaw/pull/6454) | fix: enable reasoning flag for Kimi K2.5 in Moonshot provider (#6451) | 1 | 1 | #6451 |
| [#6493](https://github.com/openclaw/openclaw/pull/6493) | fix(tts): add WhatsApp support for Opus audio output | 1 | 1 | #6491 |
| [#6509](https://github.com/openclaw/openclaw/pull/6509) | fix(slack): pass threadId param in read action | 1 | 1 | #6363 |
| [#6518](https://github.com/openclaw/openclaw/pull/6518) | feat(matrix): add inbound message debouncing | 1 | 1 | #6507 |
| [#7459](https://github.com/openclaw/openclaw/pull/7459) | fix(signal): resolve mention placeholders to actual names | 1 | 1 | #7457 |
| [#7562](https://github.com/openclaw/openclaw/pull/7562) | fix: nostr plugin filter double-wrapping in subscribeMany | 1 | 1 | #7448 |
| [#7566](https://github.com/openclaw/openclaw/pull/7566) | fix: eliminate punycode deprecation warning | 1 | 1 | #7551 |
| [#7567](https://github.com/openclaw/openclaw/pull/7567) | fix: remove false positive context overflow detection | 1 | 1 | #7483 |
| [#8469](https://github.com/openclaw/openclaw/pull/8469) | fix(auth): detect actual keychain account name when writing Claude CLI credentials | 1 | 1 | #8447 |
| [#8473](https://github.com/openclaw/openclaw/pull/8473) | fix(gateway): prevent spurious restarts on meta.lastTouchedAt changes | 1 | 1 | #8442 |
| [#8474](https://github.com/openclaw/openclaw/pull/8474) | fix(subagent): inherit target agent's model.primary when spawning | 1 | 1 | #8460 |
| [#8613](https://github.com/openclaw/openclaw/pull/8613) | fix(ui): add size constraints to callout SVG icons | 1 | 2 | #8609 |
| [#8614](https://github.com/openclaw/openclaw/pull/8614) | fix(browser): detect early chromium exit to prevent startup hang | 1 | 1 | #8611 |
| [#8660](https://github.com/openclaw/openclaw/pull/8660) | fix: respect agents.defaults.models.*.params.maxTokens in image tool | 1 | 2 | #8096 |
| [#8661](https://github.com/openclaw/openclaw/pull/8661) | fix: display rate limit errors correctly instead of as context overflow | 1 | 2 | #8047 |
| [#6257](https://github.com/openclaw/openclaw/pull/6257) | Fix: Create sensitive directories with mode 0o700 | 2 | 1 | #6251 |
| [#6878](https://github.com/openclaw/openclaw/pull/6878) | fix(memory-flush): instruct agents to append rather than overwrite memory files | 2 | 1 | #6877 |
| [#7355](https://github.com/openclaw/openclaw/pull/7355) | fix: preserve base64 case in Signal group ID normalization | 2 | 1 | #7354 |
| [#7558](https://github.com/openclaw/openclaw/pull/7558) | fix: Handle Grammy/Telegram network errors to prevent gateway crashes | 2 | 2 | #7553 |
| [#7569](https://github.com/openclaw/openclaw/pull/7569) | fix: add null checks to prevent TypeError in subagent spawn | 2 | 1 | #7443 |
| [#7685](https://github.com/openclaw/openclaw/pull/7685) | fix: include transcript usage in /status and session_status token counter | 2 | 1 | #7681 |
| [#8166](https://github.com/openclaw/openclaw/pull/8166) | fix(telegram): lifecycle fixes for duplicate messages and auto-recovery [AI-assisted] | 2 | 3 | #8140 |
| [#8598](https://github.com/openclaw/openclaw/pull/8598) | fix: emit agent events for CLI agents targeting webchat | 2 | 2 | #8583 |
| [#8617](https://github.com/openclaw/openclaw/pull/8617) | fix: truncate large console payloads before writing to file log | 2 | 3 | #8610 |
| [#8633](https://github.com/openclaw/openclaw/pull/8633) | fix: support wildcard patterns (* and **) in exec allowlist | 2 | 2 | #8585 |
| [#8638](https://github.com/openclaw/openclaw/pull/8638) | fix: support CIDR ranges in gateway.trustedProxies configuration | 2 | 2 | #8552 |
| [#8642](https://github.com/openclaw/openclaw/pull/8642) | fix: improve launchctl bootstrap error messages for GUI domain issues | 2 | 3 | #8619 |
| [#8658](https://github.com/openclaw/openclaw/pull/8658) | fix: bind sandbox browser bridge to all interfaces for container access | 2 | 3 | #8273 |
| [#8693](https://github.com/openclaw/openclaw/pull/8693) | fix: use configured baseUrl for Ollama model discovery | 2 | 1 | #8663 |
| [#8701](https://github.com/openclaw/openclaw/pull/8701) | fix: default enabled to true for cron jobs created via tool API | 2 | 1 | #8672 |
| [#4358](https://github.com/openclaw/openclaw/pull/4358) | fix: trim leading newlines from streaming/block-flush text output | 3 | 2 | #7689 |
| [#4397](https://github.com/openclaw/openclaw/pull/4397) | fix: prevent sub-agent announces from bypassing queued user messages | 3 | 2 | #7690 |
| [#8471](https://github.com/openclaw/openclaw/pull/8471) | fix(subagent): add defensive checks for undefined string fields | 3 | 1 | #8445 |
| [#8825](https://github.com/openclaw/openclaw/pull/8825) | fix: prevent cron infinite retry loop with exponential backoff | 3 | 2 | #8520 |
| [#1856](https://github.com/openclaw/openclaw/pull/1856) | fix: untrack dist/control-ui build artifacts | 4 | 1 | #1838 |
| [#6899](https://github.com/openclaw/openclaw/pull/6899) | fix: guard against NaN reserveTokens in compaction safeguard | 4 | 2 | #7691 |
| [#8607](https://github.com/openclaw/openclaw/pull/8607) | fix: sanitize tool names with leading/trailing whitespace | 4 | 1 | #8595 |
| [#8024](https://github.com/openclaw/openclaw/pull/8024) | fix(slack): resolve channel names via directory for cross-account messaging | 5 | 1 | #8018 |
| [#8764](https://github.com/openclaw/openclaw/pull/8764) | fix(slack): respect replyToMode=off for threading | 5 | 4 | #5470 |
| [#8167](https://github.com/openclaw/openclaw/pull/8167) | fix(failover): treat HTTP 5xx errors as failover-worthy [AI-assisted] | 6 | 5 | #8112 |
| [#9011](https://github.com/openclaw/openclaw/pull/9011) | fix(session): auto-recovery for corrupted tool responses [AI-assisted] | 6 | 4 | #8946 |
| [#9012](https://github.com/openclaw/openclaw/pull/9012) | fix(memory): resilient flush for large sessions [AI-assisted] | 7 | 4 | #8932 |
| [#4319](https://github.com/openclaw/openclaw/pull/4319) | fix(agents): avoid global lane lock during auto-compaction + prevent double-compaction | 8 | 1 | #7688 |
| [#8270](https://github.com/openclaw/openclaw/pull/8270) | fix: support snake_case 'tool_use' in transcript repair (#8264) | 24 | 8 | #8264 |
