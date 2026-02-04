# Priority PRs for Review

Repository: [openclaw/openclaw](https://github.com/openclaw/openclaw)

Total: 90 PRs (sorted by files changed)

| PR | Title | Files | Commits | Fixes |
|----|-------|-------|---------|-------|
| [#1962](https://github.com/openclaw/openclaw/pull/1962) | fix: release session locks on process termination [AI-assisted] | 1 | 2 | #1951 |
| [#6493](https://github.com/openclaw/openclaw/pull/6493) | fix(tts): add WhatsApp support for Opus audio output | 1 | 1 | #6491 |
| [#6518](https://github.com/openclaw/openclaw/pull/6518) | feat(matrix): add inbound message debouncing | 1 | 1 | #6507 |
| [#7703](https://github.com/openclaw/openclaw/pull/7703) | fix: remove Ollama from reasoning tag provider check | 1 | 1 | #2279 |
| [#7760](https://github.com/openclaw/openclaw/pull/7760) | fix(agents): resolve message ordering conflict during tool execution | 1 | 1 | #7694 |
| [#8282](https://github.com/openclaw/openclaw/pull/8282) | Fix: Enable browser downloads via CDP Browser.setDownloadBehavior | 1 | 1 | #8268 |
| [#8292](https://github.com/openclaw/openclaw/pull/8292) | Fix: Enable Chrome downloads via CDP Browser.setDownloadBehavior | 1 | 1 | #8268 |
| [#8484](https://github.com/openclaw/openclaw/pull/8484) | fix: infer --auth-choice from API key flags during non-interactive onboarding | 1 | 1 | #8481 |
| [#8526](https://github.com/openclaw/openclaw/pull/8526) | fix(docker): copy extension package.json files before pnpm install | 1 | 1 | #5292, #6151, #6989 |
| [#8613](https://github.com/openclaw/openclaw/pull/8613) | fix(ui): add size constraints to callout SVG icons | 1 | 2 | #8609 |
| [#8660](https://github.com/openclaw/openclaw/pull/8660) | fix: respect agents.defaults.models.*.params.maxTokens in image tool | 1 | 2 | #8096 |
| [#8661](https://github.com/openclaw/openclaw/pull/8661) | fix: display rate limit errors correctly instead of as context overflow | 1 | 2 | #8047 |
| [#8671](https://github.com/openclaw/openclaw/pull/8671) | fix: skip auth profile cooldown and rotation for format errors | 1 | 2 | #8434 |
| [#8675](https://github.com/openclaw/openclaw/pull/8675) | fix: Gemini batch embeddings state path, enum values, and download URL | 1 | 1 | #5774 |
| [#8677](https://github.com/openclaw/openclaw/pull/8677) | fix: add retry logic to OAuth token refresh | 1 | 4 | #8673 |
| [#8683](https://github.com/openclaw/openclaw/pull/8683) | fix: Exec approval bypass via client-controlled flags in system.run | 1 | 1 | #8682 |
| [#8697](https://github.com/openclaw/openclaw/pull/8697) | fix: Playwright download suggested filename allows path traversal writes | 1 | 1 | #8696 |
| [#8745](https://github.com/openclaw/openclaw/pull/8745) | fix(gateway): respect gateway.port config and --port CLI flag | 1 | 1 | #7626 |
| [#8749](https://github.com/openclaw/openclaw/pull/8749) | fix(whatsapp): apply hierarchical mediaMaxMb config resolution | 1 | 1 | #7847 |
| [#8755](https://github.com/openclaw/openclaw/pull/8755) | feat(install): add Arch Linux support to install.sh | 1 | 1 | #8051 |
| [#8870](https://github.com/openclaw/openclaw/pull/8870) | Gateway: ignore venvs in skills watcher | 1 | 1 | #8841 |
| [#8941](https://github.com/openclaw/openclaw/pull/8941) | fix(telegram): process webhook updates asynchronously | 1 | 2 | #8907 |
| [#8987](https://github.com/openclaw/openclaw/pull/8987) | fix(browser): correct Chrome extension path resolution for global npm installs | 1 | 1 | #8974 |
| [#9031](https://github.com/openclaw/openclaw/pull/9031) | fix: write-cli-compat — derive shim re-exports from barrel→inner bindings | 1 | 4 | #9015 |
| [#9040](https://github.com/openclaw/openclaw/pull/9040) | fix(security): throw on config validation failure instead of returning empty config | 1 | 1 | #5052 |
| [#9043](https://github.com/openclaw/openclaw/pull/9043) | fix: graceful degradation when hooks.token is missing | 1 | 1 | #3033 |
| [#9045](https://github.com/openclaw/openclaw/pull/9045) | fix: add clear error message for legacy root-level aliases key | 1 | 1 | #7820 |
| [#9061](https://github.com/openclaw/openclaw/pull/9061) | fix(cron): ensure nextRunAtMs is always set when creating jobs | 1 | 2 | #9056 |
| [#9080](https://github.com/openclaw/openclaw/pull/9080) | Fix: Use configured model for memory file slug generation | 1 | 4 | #9074 |
| [#9082](https://github.com/openclaw/openclaw/pull/9082) | Fix: FD leak in bash-tools by properly destroying child process streams | 1 | 1 | #9068 |
| [#9087](https://github.com/openclaw/openclaw/pull/9087) | fix(exec): close child stdio streams on session exit | 1 | 1 | #9068 |
| [#9088](https://github.com/openclaw/openclaw/pull/9088) | fix(cron): ensure nextRunAtMs is computed when enabled is undefined (#9056) | 1 | 1 | #9056 |
| [#9114](https://github.com/openclaw/openclaw/pull/9114) | Fix: Reduce NO_TIMEOUT_MS to 24 days to avoid Node.js overflow warning | 1 | 1 | #9083 |
| [#9126](https://github.com/openclaw/openclaw/pull/9126) | fix(macOS): prevent recursive menu nesting in status bar | 1 | 1 | #9019 |
| [#9137](https://github.com/openclaw/openclaw/pull/9137) | fix(doctor): resolve symlinks before comparing state directories | 1 | 1 | #9136 |
| [#9144](https://github.com/openclaw/openclaw/pull/9144) | Fix: Resolve symlinks in doctor state directory check to prevent false positives | 1 | 1 | #9136 |
| [#9148](https://github.com/openclaw/openclaw/pull/9148) | Fix: Speed up shell completion generation from ~4.6s to <200ms | 1 | 2 | #9129 |
| [#9158](https://github.com/openclaw/openclaw/pull/9158) | perf(completion): add fast path for cached completions | 1 | 1 | #9129 |
| [#4196](https://github.com/openclaw/openclaw/pull/4196) | fix: add missing firecrawl schema to tools.web.fetch config | 2 | 2 | #2527 |
| [#6473](https://github.com/openclaw/openclaw/pull/6473) | fix(telegram): include threadId in OriginatingTo for DM topics | 2 | 2 | #6417 |
| [#6521](https://github.com/openclaw/openclaw/pull/6521) | fix: addressed style issue for chat compose and thread on mobile | 2 | 3 | #6412 |
| [#8303](https://github.com/openclaw/openclaw/pull/8303) | fix(browser): enable downloads via CDP Browser.setDownloadBehavior | 2 | 1 | #8268 |
| [#8307](https://github.com/openclaw/openclaw/pull/8307) | fix(cron): improve tool description with reliable reminder guidance | 2 | 1 | #8298 |
| [#8398](https://github.com/openclaw/openclaw/pull/8398) | Fix: preserve modelOverride in agent handler (#5369) | 2 | 2 | #5369 |
| [#8654](https://github.com/openclaw/openclaw/pull/8654) | fix(agents): sanitize tool names in session transcript repair (#8595) | 2 | 2 | #8595 |
| [#8693](https://github.com/openclaw/openclaw/pull/8693) | fix: use configured baseUrl for Ollama model discovery | 2 | 1 | #8663 |
| [#8701](https://github.com/openclaw/openclaw/pull/8701) | fix: default enabled to true for cron jobs created via tool API | 2 | 1 | #8672 |
| [#8718](https://github.com/openclaw/openclaw/pull/8718) | fix: sanitize download filenames to prevent path traversal (CWE-22) | 2 | 2 | #8696 |
| [#8748](https://github.com/openclaw/openclaw/pull/8748) | fix(config): add helpful error for root-level aliases key | 2 | 1 | #7820 |
| [#8752](https://github.com/openclaw/openclaw/pull/8752) | fix: add CIDR notation support for trustedProxies config | 2 | 1 | #8026 |
| [#8782](https://github.com/openclaw/openclaw/pull/8782) | fix: resolve relative paths in MEDIA: directive | 2 | 1 | #8759 |
| [#8787](https://github.com/openclaw/openclaw/pull/8787) | fix(web): resolve relative paths in MEDIA directive before reading files | 2 | 1 | #8759 |
| [#8805](https://github.com/openclaw/openclaw/pull/8805) | [Bug Fix][AI-assisted] Refresh Copilot token before expiry and retry on auth errors | 2 | 3 | #8808 |
| [#8815](https://github.com/openclaw/openclaw/pull/8815) | fix: correct OpenRouter default model reference (#2373) | 2 | 1 | #2373 |
| [#8866](https://github.com/openclaw/openclaw/pull/8866) | fix(session): remove orphaned tool_result after history trimming | 2 | 1 | #8778 |
| [#8957](https://github.com/openclaw/openclaw/pull/8957) | fix(errors): prevent false positive context overflow detection in normal responses | 2 | 1 | #8847 |
| [#8979](https://github.com/openclaw/openclaw/pull/8979) | fix(sessions_send): avoid unintended A2A flow causing self-echo | 2 | 1 | #7804 |
| [#8985](https://github.com/openclaw/openclaw/pull/8985) | fix(telegram): preserve forum topic context for pairing auto-replies | 2 | 2 | #8820 |
| [#9039](https://github.com/openclaw/openclaw/pull/9039) | fix(telegram): preserve DM topic threadId in deliveryContext | 2 | 2 | #8891 |
| [#9060](https://github.com/openclaw/openclaw/pull/9060) | Fix: Preserve scheduled cron jobs after gateway restart | 2 | 2 | #9022 |
| [#9062](https://github.com/openclaw/openclaw/pull/9062) | Fix: daemon-cli barrel exports truncation causing update failures | 2 | 2 | #9015 |
| [#9064](https://github.com/openclaw/openclaw/pull/9064) | fix: validate model references against catalog in config.set/patch/apply | 2 | 2 | #8551 |
| [#9076](https://github.com/openclaw/openclaw/pull/9076) | fix(media): strip audio attachments after successful transcription | 2 | 2 | #4197 |
| [#9086](https://github.com/openclaw/openclaw/pull/9086) | Fix: Discord mention detection when mentionedUsers is incomplete | 2 | 3 | #9069 |
| [#9093](https://github.com/openclaw/openclaw/pull/9093) | fix(discord): improve mention detection with limited message content intent (#9069) | 2 | 2 | #9069 |
| [#9106](https://github.com/openclaw/openclaw/pull/9106) | fix(matrix): override DM detection for rooms in groups config | 2 | 2 | #7718 |
| [#9122](https://github.com/openclaw/openclaw/pull/9122) | fix(webchat): constrain .chat-new-messages to button size | 2 | 1 | #8944, #8960 |
| [#9149](https://github.com/openclaw/openclaw/pull/9149) | Fix: Allow QMD backend to work without OpenAI auth | 2 | 3 | #9143 |
| [#9154](https://github.com/openclaw/openclaw/pull/9154) | fix(doctor): resolve symlinks before comparing state directories | 2 | 1 | #9136 |
| [#8742](https://github.com/openclaw/openclaw/pull/8742) | fix(webchat): hide internal system messages from UI (#7440) | 3 | 1 | #7440 |
| [#8743](https://github.com/openclaw/openclaw/pull/8743) | fix(llm): cap max_tokens to remaining context window | 3 | 1 | #7587, #7587 |
| [#8751](https://github.com/openclaw/openclaw/pull/8751) | fix(security): use 0o600 permissions for session transcript files | 3 | 1 | #7862 |
| [#8753](https://github.com/openclaw/openclaw/pull/8753) | fix(telegram): add config option to disable acknowledgments | 3 | 1 | #8029 |
| [#8825](https://github.com/openclaw/openclaw/pull/8825) | fix: prevent cron infinite retry loop with exponential backoff | 3 | 2 | #8520 |
| [#9118](https://github.com/openclaw/openclaw/pull/9118) | Fix: Refresh version and commit hash periodically to reflect git updates | 3 | 1 | #9105 |
| [#8538](https://github.com/openclaw/openclaw/pull/8538) | Fix: Prevent infinite retry loop in cron isolated tasks (#8520) | 4 | 1 | #8520 |
| [#8607](https://github.com/openclaw/openclaw/pull/8607) | fix: sanitize tool names with leading/trailing whitespace | 4 | 1 | #8595 |
| [#8779](https://github.com/openclaw/openclaw/pull/8779) | fix(security): use constant-time comparison for token validation | 4 | 3 | #6021 |
| [#9014](https://github.com/openclaw/openclaw/pull/9014) | [Fix] Handle both sessions list formats in subagent-spawner hook | 4 | 1 | #8931 |
| [#9124](https://github.com/openclaw/openclaw/pull/9124) | fix: improve error messaging when API keys hit spending limits | 4 | 2 | #9067 |
| [#9127](https://github.com/openclaw/openclaw/pull/9127) | fix(doctor): clarify default agent labeling | 4 | 2 | #8947 |
| [#8756](https://github.com/openclaw/openclaw/pull/8756) | fix(tools): respect model parameter in sessions_spawn | 5 | 1 | #8169 |
| [#8764](https://github.com/openclaw/openclaw/pull/8764) | fix(slack): respect replyToMode=off for threading | 5 | 4 | #5470 |
| [#9112](https://github.com/openclaw/openclaw/pull/9112) | Fix: Prevent double SIGUSR1 restart on model switch | 5 | 3 | #9097 |
| [#9156](https://github.com/openclaw/openclaw/pull/9156) | fix(status): refresh version/commit on gateway restart | 5 | 1 | #9105 |
| [#9011](https://github.com/openclaw/openclaw/pull/9011) | fix(session): auto-recovery for corrupted tool responses [AI-assisted] | 6 | 4 | #8946 |
| [#3527](https://github.com/openclaw/openclaw/pull/3527) | fix: detect and manage systemd system services | 7 | 17 | #1818 |
| [#9012](https://github.com/openclaw/openclaw/pull/9012) | fix(memory): resilient flush for large sessions [AI-assisted] | 7 | 4 | #8932 |
| [#8975](https://github.com/openclaw/openclaw/pull/8975) | feat(feishu): comprehensive enhancements for Feishu channel | 12 | 11 | #8746, #8747, #8692, #8722 |
| [#7286](https://github.com/openclaw/openclaw/pull/7286) | feat(matrix): Add multi-account support to Matrix channel | 13 | 3 | #3165, #3085 |
