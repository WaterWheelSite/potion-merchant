# Analytics and Privacy — Potion Merchant

Owner: `modules/analytics-and-privacy.md` · Version 1.0.0 · Decision: `DEC-009` (optional, opt-in, default-off anonymous gameplay analytics; no ads, no purchases, no PII).
This game can be fully completed with analytics **Off**. No event is transmitted before explicit consent. No advertising identifiers, location, contacts, camera, microphone, photos, account or free-text data are collected.

## 1. Principles and privacy

- **Collect only what answers a stated question.** Every event exists to answer one of: is a request confusing, are hints/assists reached, does the tutorial teach the rule, do players stop at natural points, where do technical errors occur. If an event does not change a design or QA decision, it is not collected.
- **Opt-in, default Off:** `SCR-POPUP-05` appears before any analytics on first launch; the toggle is Off, and **Continue Without Sharing** is the primary/default button. Rejecting is as easy as accepting and blocks nothing. Consent can be changed any time in Settings → Data & Privacy; withdrawing stops transmission immediately and clears unsent queued events.
- **No transmission before consent:** with consent Off, the analytics wrapper is not initialised; no event is created, queued or sent. Boot/menu/Consent screens themselves are not tracked. The local-only `error_logged` diagnostic stays on device unless consent is On.
- **Anonymous identifiers only:** `install_id` = random UUID generated on device, not derived from hardware, account or personal data; resettable in Data & Privacy; `session_id` = random ephemeral token per run, discarded on exit. No device model, OS username, IP-derived location, precise location, contacts or advertising ID is collected. IP address is inherent to any network request; logs are not used to derive location and retention is minimal (see `release-legal.md` data inventory).
- **Minimisation and child safety:** audience 10+; no account, chat, UGC, social features or purchases. No behavioural advertising or personalisation. Events use categorical buckets, never free text. Children are not targeted with data collection; the same off-by-default consent applies to all players.
- **Offline queue:** max **500 events**, 30-day expiry, oldest dropped first; each event has a dedupe key `session_id + event_name + seq`; queue stored locally only while consent is On; consent withdrawal clears it. Send schedule: at app pause/exit or after 20 queued events, whichever first; failure retries with exponential backoff (1 min, 5 min, 30 min) and never blocks play.
- **Abstract wrapper:** `IAnalyticsSink` (`Track`, `SetConsent`, `Flush`, `ResetInstallId`) with a no-op sink when consent is Off and a test recorder sink for QA. No vendor, SDK, network or mediation tool is named anywhere in this package.
- **Logs:** no PII, tokens, full file paths or free text. Error events carry a category and a short enum code only.

## 2. Event schema (24 events)

Common parameters: `app_version` (string, required on every event), `platform` (`windows` / `steamdeck`, required), `install_id` (random UUID, required for transmission), `session_id` (random ephemeral, required), `seq` (int, required, monotonic in session). All events are **Analytics** consent category unless noted; all allow offline queueing while consent is On. Event names are `snake_case`, version 1, stable.

| Event ID | Event name | Version | When fired | Parameters (name: type, required/optional) | Consent category | Offline allowed? | Dedupe key | Purpose / decision |
|---|---|---|---|---|---|---|---|---|
| `ANL-001` | `app_open` | 1 | App process launch, after consent check (only if consent already On) | `launch_source`: enum `desktop` (optional) | Analytics | Yes | `session_id+app_open+seq` | Count launches, cold-start health correlation |
| `ANL-002` | `first_open` | 1 | First time the game reaches Main Menu; only transmitted if consent On | none beyond common | Analytics | Yes | `install_id+first_open` | Onboarding cohort anchor; sent once per install |
| `ANL-003` | `session_start` | 1 | Enter Main Menu from Boot (consent On) | `is_first_session`: bool (required), `consent_age_days`: int bucket (optional) | Analytics | Yes | `session_id+session_start` | Session denominator for funnels and session length |
| `ANL-004` | `consent_changed` | 1 | Saving consent as On or withdrawing; only sent when turning On; withdrawal is recorded locally and nothing is sent after | `analytics_consent`: bool (required; always true when transmitted), `source`: enum `first_run` / `settings` (required) | Analytics | Yes | `session_id+consent_changed+seq` | Consent audit; verify opt-in rate and withdrawal handling |
| `ANL-005` | `tutorial_step` | 1 | Each guided step in `LVL-01-01` completes or is skipped (consent On) | `step`: int 1–4 (required), `outcome`: enum `completed` / `skipped` (required) | Analytics | Yes | `session_id+tutorial_step+step` | Find confusing tutorial steps; fix onboarding |
| `ANL-006` | `tutorial_complete` | 1 | First valid Decant in `LVL-01-01` | `dewdrops`: int 1–3 (required), `hint_used`: bool (required), `seconds_bucket`: enum `0-60` / `61-120` / `121-240` / `241+` (required) | Analytics | Yes | `install_id+tutorial_complete` | Onboarding completion and pacing |
| `ANL-007` | `tutorial_skipped` | 1 | Player selects Skip Tutorial on first run | `at_step`: int 1–4 (required) | Analytics | Yes | `session_id+tutorial_skipped` | Skip rate; ensure later hints cover the rules |
| `ANL-008` | `request_start` | 1 | Begin Brewing from Request Card (`SCR-REQUEST-01`) | `request_id`: enum `LVL-*` (required), `mode`: enum `first` / `rebrew` / `finale` (required), `attempt_number`: int for this request in save (required) | Analytics | Yes | `session_id+request_start+request_id+attempt_number` | Request funnel denominator, re-brew behaviour |
| `ANL-009` | `ingredient_placed` | 1 | Bottle placed in a slot (not on swap preview) | `request_id`: enum (required), `ingredient_id`: enum `ING-*` (required), `slot`: enum `base` / `heart` / `finish` / `crown` (required), `placed_count`: int 1–4 (required) | Analytics | Yes | `session_id+ingredient_placed+seq` | Confusion analysis (forbidden/extra picks), shelf usability |
| `ANL-010` | `request_fizzle` | 1 | Invalid Decant resolves as Soft Fizzle | `request_id`: enum (required), `fail_flags`: string enum set joined by `+` from `missing`, `forbidden`, `temper`, `count` (required), `fizzle_index`: int in this attempt (required), `missing_count`: int 0–4 (required), `forbidden_hit`: bool (required) | Analytics | Yes | `session_id+request_fizzle+request_id+fizzle_index` | Identify unfair/confusing requests; decide hint copy fixes |
| `ANL-011` | `request_brew_valid` | 1 | Valid Decant resolves (first-time or re-brew) | `request_id`: enum (required), `dewdrops`: int 1–3 (required), `clean`: bool (required), `minimal`: bool (required), `ingredient_count`: int (required), `hint_tier_max`: int 0–3 (required), `fizzle_count`: int (required) | Analytics | Yes | `session_id+request_brew_valid+seq` | Mastery curve vs `ASM` 3-Dewdrop targets; hint effect without penalties |
| `ANL-012` | `request_complete` | 1 | First completion of a request (Summary opens) | `request_id`: enum (required), `dewdrops`: int 1–3 (required), `hint_tier_max`: int 0–3 (required), `fizzle_count`: int (required), `minutes_bucket`: enum `0-4` / `5-8` / `9-12` / `13+` (required), `was_rebrew`: bool (required) | Analytics | Yes | `install_id+request_complete+request_id` | Completion funnel, pace, difficulty tuning |
| `ANL-013` | `hint_opened` | 1 | Hint panel opens or a new tier tab is selected | `request_id`: enum (required), `tier`: enum `nudge` / `point` / `plan` (required), `fizzle_count`: int (required), `selection_state`: enum `empty` / `invalid` / `valid` (required) | Analytics | Yes | `session_id+hint_opened+request_id+tier+fizzle_count` | Hint usage and whether hints reduce fizzles; never a penalty |
| `ANL-014` | `assist_offered` | 1 | Gentle Assist toast appears after 3 invalid Decants | `request_id`: enum (required), `fizzle_count`: int = 3 (required) | Analytics | Yes | `session_id+assist_offered+request_id` | Measure stuck rate; should be under target |
| `ANL-015` | `ingredient_gathered` | 1 | New Memory Trace completed | `ingredient_id`: enum `ING-*` (required), `site_id`: enum `SITE-01`..`SITE-04` (required), `hold_ms_bucket`: enum `1200-1999` / `2000-3999` / `4000+` (required) | Analytics | Yes | `install_id+ingredient_gathered+ingredient_id` | Excursion readability; identify missed traces |
| `ANL-016` | `echo_shard_collected` | 1 | Echo Shard collected | `shard_id`: enum `SHARD-01`..`SHARD-08` (required), `site_id`: enum (required), `total_collected`: int 1–8 (required) | Analytics | Yes | `install_id+echo_shard_collected+shard_id` | Optional exploration engagement |
| `ANL-017` | `story_beat_shown` | 1 | A story beat overlay opens (intro, outro, chapter, prologue, epilogue, or Journal replay) | `beat_id`: enum `STB-001`..`STB-040` (required), `source`: enum `request_intro` / `request_outro` / `chapter` / `prologue` / `echo` / `epilogue` / `journal_replay` (required), `line_count`: int = 2 (required) | Analytics | Yes | `session_id+story_beat_shown+beat_id+seq` | Story delivery and replay engagement |
| `ANL-018` | `story_beat_skipped` | 1 | Skip pressed on a beat overlay | `beat_id`: enum (required), `source`: enum (required), `line_reached`: int 1–2 (required) | Analytics | Yes | `session_id+story_beat_skipped+beat_id+seq` | Find overlong/confusing beats; skip rate, never a penalty |
| `ANL-019` | `shop_restored` | 1 | Chapter restoration overlay first shown | `chapter_id`: enum `CHP-01`..`CHP-04` (required), `restoration_id`: enum `R1`..`R4` (required), `total_completed_requests`: int (required) | Analytics | Yes | `install_id+shop_restored+restoration_id` | Milestone pacing and chapter completion |
| `ANL-020` | `ending_chosen` | 1 | Final ending confirmed | `ending_id`: enum `open_spring` / `many_hands` (required), `mode`: enum `first` / `replay` (required), `echoes_completed`: int 0–4 (required), `festival_completed`: bool (required) | Analytics | Yes | `install_id+ending_chosen+mode+ending_id+seq` | Confirm equal choice presentation; neither ending is "better" |
| `ANL-021` | `journal_opened` | 1 | Journal opens | `tab`: enum `requests` / `ingredients` / `story` (required), `source_screen`: enum `hub` / `pause` / `summary` (required) | Analytics | Yes | `session_id+journal_opened+tab+seq` | Collection usability, replay interest |
| `ANL-022` | `setting_changed` | 1 | Any Settings control changes | `setting`: enum `master_volume` / `music_volume` / `sfx_volume` / `haptics` / `fullscreen` / `resolution` / `vsync` / `brightness` / `text_scale` / `reduced_motion` / `high_contrast` / `colourblind_palette` / `auto_advance` / `story_tips` / `hold_free_listen` / `analytics` (required), `old_value_bucket`: enum/bool (required), `new_value_bucket`: enum/bool (required) | Analytics | Yes | `session_id+setting_changed+setting+seq` | Accessibility adoption, defaults validation |
| `ANL-023` | `session_end` | 1 | Clean quit, return to menu or app background end-of-session marker | `duration_bucket`: enum `0-5m` / `5-15m` / `15-25m` / `25-45m` / `45m+` (required), `requests_completed`: int (required), `reason`: enum `app_quit` / `return_to_menu` / `session_goal` / `app_backgrounded` / `error` (required) | Analytics | Yes | `session_id+session_end` | Session length, natural stopping points, error exits |
| `ANL-024` | `error_logged` | 1 | Handled error boundary in save/content/audio/asset loading | `category`: enum `save_load` / `save_write` / `content` / `asset` / `audio` / `ui` / `other` (required), `code`: enum short code `E-SAVE-01`.. (required), `recoverable`: bool (required) | Technical | Yes | `session_id+error_logged+code+seq` | Technical health; no paths, no PII, no stack traces |

**Forbidden parameters:** name, email, account ID, IP-derived location, precise location, contacts, device serial, advertising ID, microphone/camera/photo, free text, save file contents, OS username, full file paths.

## 3. Funnels and healthy-engagement KPIs

All targets are `ASM` starting values and must be validated on real opt-in cohorts; they are not promises of retention or revenue.

| KPI ID | KPI | Formula | Segment / window | Target range (`ASM`) | Decision use |
|---|---|---|---|---|---|
| `KPI-01` | Tutorial completion | `tutorial_complete` ÷ (`tutorial_complete` + `tutorial_skipped`) among installed players who reached Main Menu | New installs, first session | ≥85% complete; skip ≤15% | If low, fix tutorial prompts (never add pressure) |
| `KPI-02` | First request completion | `request_complete(LVL-01-01)` ÷ `first_open` | New installs, first 7 days | ≥90% | If low, examine fizzle flags and hint open |
| `KPI-03` | Main request completion rate | `request_complete` unique ÷ `request_start(first)` per `request_id` | Consented players, 30 days | ≥95% overall; no main request <85% without a documented fix plan | Find blocked/confusing requests; all are no-fail so low rates signal UX defects |
| `KPI-04` | First-brew 3-Dewdrop rate | `request_brew_valid` with `dewdrops=3` and `fizzle_count=0` ÷ first attempts per request | By `request_id` | Within ±10 percentage points of the `ASM` target in `levels.md` | Recalibrate distractors/hints if far off; keep the puzzle fair |
| `KPI-05` | Fizzle rate | `request_fizzle` ÷ (`request_fizzle` + `request_brew_valid`) | Per request | ≤35% overall; tutorial ≤15% | If high, clarify icon/text or hint nudge; never sell help |
| `KPI-06` | Hint usage | Requests with ≥1 `hint_opened` ÷ completed requests | Per request | 15–40% (tutorial may be higher) | Ensure hints are discoverable, not required; a 0% rate may mean hidden button |
| `KPI-07` | Assist offer rate | `assist_offered` unique requests ÷ started requests | Per request | <5% of requests | If high, fix that request's fairness/legibility |
| `KPI-08` | Session length distribution | `session_end` `duration_bucket` | Consented sessions, weekly | Median bucket `15-25m`; ≥70% end by `app_quit`/`return_to_menu`/`session_goal` | Check for overly long sessions with fatigue or short frustrated exits |
| `KPI-09` | Requests per session | `request_complete` ÷ sessions | Weekly | 2–3 main requests median | Validate session model |
| `KPI-10` | Story skip rate | `story_beat_skipped` ÷ `story_beat_shown` | By beat and source | <25% overall; investigate any beat >40% | Shorten/rewrite confusing beats; never force unskippable scenes |
| `KPI-11` | Return behaviour (D1/D7/D30) | Distinct `install_id` with a session on day N after `first_open` ÷ installs with `first_open` | Consented installs | D1 20–35%; D7 8–15%; D30 2–6% (`ASM`, validate; no promise) | Inform whether the story hook lands; never use to justify pressure or notifications |
| `KPI-12` | Accessibility adoption | `setting_changed` counts for reduced motion, text scale >100, high contrast, colourblind palette, sound-off volumes | Consented players | Track only; no target | Ensure accessibility features are findable; check their stability |
| `KPI-13` | Crash-free sessions | Sessions without an abnormal exit ÷ all sessions (technical service or local logs) | All installs, regardless of consent where platform crash data allows | ≥99.5% | P0/P1 defect triage |
| `KPI-14` | Handled error rate | `error_logged` ÷ sessions | Weekly | <1% recoverable errors; 0 unrecoverable save/data-loss errors | Fix save/content issues before launch |
| `KPI-15` | Thank You Test (playtest) | Participants answering "Would you be glad tomorrow that you played?" Yes ÷ participants | Playtest rounds, post-session | ≥80% Yes | If low, redesign; do not add retention mechanics |

**Funnel checkpoints:** first_open → session_start → tutorial_complete → first `request_complete` → second `request_start` → chapter 1 `shop_restored` → chapter 4 `ending_chosen` → ending replay. Drop-offs are read with fizzle/hint/skip events to diagnose design, not to add pressure.

## 4. Decision rules

| KPI | Warning threshold (`ASM`) | Likely cause | Design action | Owner | Review cadence |
|---|---|---|---|---|---|
| Tutorial completion | <85% | Unclear Ring/tutorial prompt, text too small | Rewrite the specific tutorial step, enlarge icons, add a caption; re-test 5 players | Designer + UX | Each build / weekly |
| First request completion | <90% | Rule not understood or controls confusing | Improve in-game How to Play and Nudge hint; never gate or sell help | Designer | Weekly |
| Request completion | Any main request <85% | Unfair distractor, missing icon cue, too many notes at once | Audit request data + hints; simplify distractors; document in Decision Log | Content designer | Each content update |
| First-brew 3-Dewdrop rate | >15 pts below target | Too opaque, hidden rule | Clarify preview text, improve hint `plan`, test with 3 new players | Designer + QA | After Round 2 playtest |
| First-brew 3-Dewdrop rate | >15 pts above target (too easy) | Preview gives away minimality or distractors weak | Check Ring does not show clean/minimal; adjust distractor set, not prices/ads | Designer | After Round 2 |
| Fizzle rate | >35% on a request or >15% tutorial | Forbidden/temper confusion | Add plain-language status, reorder shelf, improve hint | Designer + UX | Weekly |
| Hint usage | <10% or >50% | Hidden button, or core rule unclear | If low, improve button salience; if high, fix the core teaching | UX + Designer | After playtest |
| Assist offer rate | ≥5% of requests | Request too hard/confusing | Simplify or rewrite request; verify evaluator/hint data | Content designer | Weekly |
| Session length | Median <10 min or >45 min | Session poorly chunked / no stopping point | Tune chapter cards/summary closure; never add timers or grind | Product owner | Weekly |
| Story skip rate | >40% on a beat | Beat too long, repetitive or confusing | Shorten to ≤2 short lines; re-test; keep skip available | Writer | After playtest |
| Return behaviour | D7 <8% | Story hook not landing, or audience mismatch | Review first-hour story/hook and clarity; **do not add notifications, streaks, FOMO or paid pressure** | Product owner | Monthly |
| Crash-free sessions | <99.5% | Runtime bug | P0/P1 fix, hotfix, regression smoke | Tech lead | Per build |
| Error rate | ≥1% of sessions | Save/content defect | Fix root cause; verify backup recovery; never blame player | Tech lead | Weekly |
| Thank You Test | <80% Yes | Experience not landing | Redesign the weak feature; record in Decision Log | Designer | Each playtest |
| Any review cluster mentioning "unfair", "greedy", "confusing" | >5% of new reviews (`ASM`) | Design/policy issue | Investigate, fix design, post transparent response; no defensive marketing | Product owner | Weekly post-launch |

**Rule:** warning signs always get a **design fix**. Never add pressure, notifications, grind, ads or purchases to compensate.

## 5. Technical health

- Track crash-free sessions, abnormal exits, cold start time bucket, scene load time bucket, frame-rate bucket (from local diagnostics; platform crash reporting may be used per platform policy without naming a vendor), memory warnings, save write failures, content/asset load failures, audio device failures and offline queue drops.
- Logs are local and sanitised; no PII, no file paths, no tokens. `error_logged` carries category + short enum code only; raw exceptions remain in sanitized local diagnostic files, never transmitted by default.
- `install_id` reset clears the identifier immediately; future events use a new UUID; old queued events are cleared.
- Analytics availability never blocks a screen; all calls are fire-and-forget behind `IAnalyticsSink`.

## 6. Experimentation and safeguards

- **No A/B tests at launch.** The game is offline and premium; there is no remote configuration requirement.
- **If a future optional experiment is run** on tutorial flow, hint copy or layout, it must: be on presentation/tutorial only; never test manipulative pressure, pay-to-win, hidden costs, darker consent, loss framing or notification guilt; pre-register sample size, primary metric and guardrail metrics (Thank You Test, fizzle rate, tutorial completion, skip rate, crash-free sessions); stop on any guardrail breach; record the result in the Decision Log.
- **Feature flags / kill switches** (local build flags or optional remote config if ever added): `analytics_enabled` (off when no valid consent), `request_enabled[LVL-*]` (safe default on; disabled request bypassed if it was a gate), `story_beat_enabled`, `reduce_particles`, `safe_mode`. A missing flag source falls back to safe local defaults; gameplay never depends on the network.
- **No data sales, no advertising, no personalisation, no cross-game tracking.**

## 7. Acceptance criteria

- [x] Event schema covers sessions, tutorial, request start/fizzle/valid/complete, hints, assist, gather, story skips, restorations, endings, settings, consent and errors with version, parameters, consent category, offline rule, dedupe key and purpose (24 events).
- [x] No event fires before consent; reject equals accept; withdrawal stops transmission and clears the queue; default Off and reject is primary.
- [x] Events are `snake_case`, versioned and routed through an abstract wrapper; no vendor/SDK/network is named.
- [x] Funnels and KPIs have formulas, `ASM` targets and decision rules.
- [x] Technical health events and log sanitisation are specified.
- [x] Experiments have guardrails and rollback; no manipulative tests; no A/B tests at launch.
- [x] Warning-sign rule is explicit: fix the design, not pressure/ads.
- [ ] Consent flow, no-pre-consent transmission and queue/withdrawal are verified in a build — **HOLD** until M3/QA (`TC-ANL-001`–`004`).

**Compliance note:** Analytics are optional, off by default, anonymous and minimal. There are no ads, purchases, behavioural targeting, notifications, social features or personal data. Rejecting consent leaves the game identical in content and completion.
