# Ethics Audit — Potion Merchant

Owner: `references/ethics.md` · Version 1.0.0 · Preset: **Standard** (full audit; runtime re-audit required at release candidate, `OQ-007`).

This audit covers every active feature family: mechanics, screens/popups, rewards, story/endings, tutorial, hub/Journal, save/error handling, analytics/consent, store copy, plus explicit N/A rows for ads, IAP, energy/timers, notifications and streaks. Rules are owned by `references/ethics.md`; this file records evidence and results. **All rows are PASS at design. Zero open FIX rows.** Runtime/release-candidate re-audit is **HOLD** until a build and playtests exist; no runtime result is claimed.

## 1. Audit table

| Audit ID | Feature (ID) | Question ID | Result (PASS / FIX) | Evidence | Fix owner and date | Re-audit result |
|---|---|---|---|---|---|---|
| `ETH-001` | MECH-001/002 Resonance Crafting | `EQ-01` | PASS (design) | Rewards come only from reading, selecting and discovering a valid brew; no payment, no chance, no loot. Evaluator is deterministic (`mechanics.md` §3.2; `data/requests/LVL-*.json`; `validate_content.py`). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-002` | SCR-CRAFT-01 Resonance preview | `EQ-03` | PASS (design) | Preview shows only real computed coverage, forbidden hits and Temper; it never advertises a limited offer or fake scarcity. Request Cards show the exact rule and never over-promise seals (`screens-and-ui.md` §7.8, §7.7). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-003` | MECH-003 Dewdrop mastery | `EQ-01` | PASS (design) | 1–3 Dewdrops come from the valid/clean/minimal formula on skill-based selection; no random or paid component (`mechanics.md` §3.2; `validate_content.py`). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-004` | MECH-003 Dewdrop mastery | `EQ-04` | PASS (design) | No difficulty spike sells help; all requests accept valid 1–3 Dewdrop brews and free hints; hints are unlimited (`mechanics.md` §7; `levels.md` §2). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-005` | MECH-003 Dewdrop mastery | `EQ-05` | PASS (design) | All 16 requests, 40 beats, 25 ingredients, 8 Echo Shards, 48 seals and both endings are reachable with zero purchases (none exist) (`economy.md` §3; `TC-ECO-002`). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-006` | Request Summary 1–3 Dewdrops | `EQ-06` | PASS (design) | Seal names are neutral and non-shaming: 'Answered', 'Clean', 'Resonant'; re-brew is optional and never framed as failure (`screens-and-ui.md` §7.10; `reward-map.md` DM-007..009). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-007` | MECH-002 Soft Fizzle DM-006 | `EQ-06` | PASS (design) | Fizzle copy lists real issues in plain language; no blame, no 'you failed', music dips 3 dB, colour/light are soft (`mechanics.md` §8; `animation-audio.md` SFX-CRAFT-003). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-008` | MECH-002 Soft Fizzle DM-006 | `EQ-09` | PASS (design) | Feedback states only computed facts (missing/forbidden/Temper/count) from the evaluator; no fake near-miss or percentage (`mechanics.md` §8; `TC-CORE-013`). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-009` | MECH-004 Hints (Nudge/Point/Plan) | `EQ-04` | PASS (design) | Hints are free and unlimited; no hint is purchasable, ad-funded or required to finish (`mechanics.md` §7; `levels.md` §4). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-010` | MECH-004 Hints (Nudge/Point/Plan) | `EQ-15` | PASS (design) | No paid hints exist; hint button is always available in the crafting header by H/button/gamepad (`mechanics.md` §7; `screens-and-ui.md` §7.9). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-011` | SCR-POPUP-07 Gentle Assist | `EQ-10` | PASS (design) | Assist is a non-modal nudge offer after 3 fizzles, with 'Show a nudge' / 'Not now' and no purchase or ad surface (`mechanics.md` §7; `screens-and-ui.md` §7.27). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-012` | Journal 'Hint-assisted' tag | `EQ-06` | PASS (design) | Neutral record of highest hint tier used; never reduces Dewdrops, story or unlocks and never labels the player (`screens-and-ui.md` §7.15; `mechanics.md` §7). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-013` | MECH-005 Excursion Listen | `EQ-08` | PASS (design) | Every gather saves immediately; player can return to Hub at any time; natural stopping points at Summary, Chapter Card, Hub and Journal (`mechanics.md` §1; `SCR-EXP-01` back rules). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-014` | MECH-005 Excursion Listen | `EQ-16` | PASS (design) | Curiosity/relatedness: listening to traces and 2-line vignettes; no fail, timer or penalty for releasing a hold (`mechanics.md` §6–7; `profile.md` needs). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-015` | STB-001..STB-040 Story beats | `EQ-08` | PASS (design) | Every beat is ≤2 lines, skippable from first frame, replayable from Journal; no trap or forced cutscene (`narrative.md` §4; `SCR-STORY-01`). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-016` | STB-001..STB-040 Story beats | `EQ-06` | PASS (design) | Automated copy scan rejects guilt/urgency phrases; tone review confirms no begging, scolding or over-promising (`narrative.md` §7; `TC-NAR-007`). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-017` | Story and world presentation | `EQ-12` | PASS (design) | Family-friendly 10+: no violence, gore, horror, sexual content, gambling, purchases, ads, social pressure or UGC; Orrin treated with empathy (`narrative.md` §1, §8; `release-legal.md` §5.1). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-018` | MECH-008 Final Choice (SCR-STORY-05) | `EQ-04` | PASS (design) | No ending is harder, better, locked or sold; both are complete and reachable (`narrative.md` §7; `economy.md` §4). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-019` | MECH-008 Final Choice (SCR-STORY-05) | `EQ-16` | PASS (design) | Autonomy/relatedness: two equal cards, neither default, no recommendation; player decides what kind of world deserves to exist (`screens-and-ui.md` §7.19). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-020` | MECH-008 Final Choice (SCR-STORY-05) | `EQ-21` | PASS (design) | Thank You test: the choice respects the player's values, has no timer or pressure, and both endings are warm and replayable (`reward-map.md` DM-016; `TC-PT-004`). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-021` | MECH-008 Final Choice (SCR-STORY-05) | `EQ-03` | PASS (design) | No countdown, 'last chance' or default; 'Not Yet — Return to Shop' is always available before confirm (`screens-and-ui.md` §7.19). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-022` | Tutorial LVL-01-01 | `EQ-10` | PASS (design) | Tutorial contains no purchase prompts, no shop entry and no ads; only free guided steps (`mechanics.md` §6; `screens-and-ui.md` §7.8). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-023` | Tutorial LVL-01-01 | `EQ-12` | PASS (design) | Ad-free, family-safe, no social pressure; skip visible; tips never block input (`mechanics.md` §6; `references/ethics.md` rule 12). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-024` | Tutorial LVL-01-01 | `EQ-19` | PASS (design) | Tutorial variants for sound-off, reduced motion, 150% text, keyboard, gamepad; wrong input returns kindly (`mechanics.md` §6; `accessibility-localization.md` A11Y-14). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-025` | MECH-007 Hub / Restoration | `EQ-16` | PASS (design) | Ownership: every chapter visibly restores a shop room (R1–R4) and ending opens R5; no cost or grind (`economy.md` §5; `art-assets.md` §1). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-026` | MECH-007 Hub / Restoration | `EQ-21` | PASS (design) | Milestones feel earned and calm; restoration reveals are skippable/reduced-motion safe and never tied to spending (`reward-map.md` DM-014; `animation-audio.md` ANM-SCR-009). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-027` | Journal collection (SCR-JOURNAL-01..03) | `EQ-06` | PASS (design) | No limited-time items, no 'missing out' copy, no misleading silhouettes; locked entries show honest state and prerequisite (`screens-and-ui.md` §7.15–7.17). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-028` | Journal re-brew | `EQ-04` | PASS (design) | Re-brewing never lowers best seal, never costs ingredients and never blocks the story; every valid brew is complete (`economy.md` §6; `TC-ECO-004`). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-029` | Reward map DM-001..DM-018 | `EQ-02` | PASS (design) | No slot-machine, coin-burst, jackpot, multiplier or betting imagery; reward hits are organic motes, seals, light and chords (`reward-map.md` §1–2; `asset-engine.md` VFX prompts avoid gambling imagery). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-030` | Reward map DM-001..DM-018 | `EQ-01` | PASS (design) | Every reward value varies only with skill/discovery (clean/resonant brew, story milestone); no payment or chance variation (`reward-map.md` §2; `mechanics.md` §3.2). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-031` | Reward VFX/audio (Steps 1–6) | `EQ-19` | PASS (design) | Every DM row has a reduced-motion version and non-colour shape/label backup; no full-screen white flash, ≤3 flashes/s (`reward-map.md` §1–2; `accessibility-localization.md` A11Y-04/05). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-032` | Reward moments and Request Summary | `EQ-21` | PASS (design) | Warm, earned, low-pressure payoffs; no dark-pattern celebration of spending or luck (`reward-map.md` §3; `TC-PT-004`). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-033` | SCR-MENU-01/02 Main Menu + Save Select | `EQ-08` | PASS (design) | Clear entry/continue/quit; 3 local slots; deleting a slot requires explicit confirm with Cancel default; no progress lost by stopping (`screens-and-ui.md` §7.2–7.3). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-034` | SCR-BOARD-01 / SCR-REQUEST-01 Request Board + Card | `EQ-03` | PASS (design) | Cards show real unlock prerequisites, requirement icons, 'Optional' Echo badges and no misleading reward previews or countdowns (`screens-and-ui.md` §7.6–7.7). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-035` | SCR-CRAFT-01 Crafting Lab | `EQ-10` | PASS (design) | No purchase, ad, shop or donation prompt exists anywhere during play; only Hint/Reset/Back/Decant (`screens-and-ui.md` §7.8; `N/A-01`/`N/A-02` in screen map). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-036` | SCR-RESULT-01 Request Summary | `EQ-13` | PASS (design) | No lose screen exists; Summary is always a positive closure with Continue primary, Re-brew optional, no interstitial or purchase prompt (`screens-and-ui.md` §7.10; `mechanics.md` §8). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-037` | SCR-RESULT-02 Chapter Card | `EQ-08` | PASS (design) | Chapter ends with warm closure, restored room, next step, and Return to Shop primary; no trap (`screens-and-ui.md` §7.11; `narrative.md` ARC-02..07). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-038` | SCR-POPUP-02 Settings / SCR-POPUP-03 How to Play | `EQ-19` | PASS (design) | Independent audio, haptics, reduced motion, high contrast, colourblind palette, text scale, hold-free Listen and consent controls; all apply live (`accessibility-localization.md` §3). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-039` | SCR-POPUP-05 Consent & Privacy | `EQ-20` | PASS (design) | Toggle default Off; 'Continue Without Sharing' primary and default; reject blocks nothing; plain-language; no pre-ticked box (`screens-and-ui.md` §7.25; `TC-ETH-004`). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-040` | ANL-001..ANL-024 Analytics | `EQ-20` | PASS (design) | No event or queue before consent On; withdrawal stops transmission and clears unsent data; anonymous UUID only; reject equals accept (`analytics-privacy.md` §1–2; `TC-ANL-002`/004). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-041` | ANL-001..ANL-024 Analytics | `EQ-18` | PASS (design) | No personal data, ads, behavioural targeting or accounts; identical Off-by-default protection for all players including children; no data sales (`analytics-privacy.md` §1; `release-legal.md` §5.2). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-042` | Save system (SYS-009) | `EQ-07` | PASS (design) | No daily streak/timer/energy; returning after any absence changes nothing; local saves never expire (`technical-plan.md` §4; `economy.md` §3). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-043` | Retention / notifications (N/A) | `EQ-17` | PASS (design) | No notifications, push messages, emails, streaks, daily gifts or events exist (`module-activation.md` not applicable). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-044` | Retention / streaks (N/A) | `EQ-07` | PASS (design) | No streak, missed-day penalty or offline earnings exist; absence has zero cost (`economy.md` §6; `module-activation.md`). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-045` | Ads (N/A) | `EQ-11` | PASS (design) | No ads of any kind (interstitial, rewarded, banner, sponsorship) exist; `AD-*` list is empty; no ad interface is implemented (`monetization.md` N/A). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-046` | Rewarded continue / ad gates (N/A) | `EQ-14` | PASS (design) | No rewarded or paid continue exists; no fail state and no ad placement exists (`module-activation.md`; `mechanics.md` §8). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-047` | IAP / Shop (N/A) | `EQ-05` | PASS (design) | No IAP, DLC, subscription, currency or paywall exists; whole game free to finish after one purchase; no free-to-play variant (`economy.md` §2; `release-legal.md` §5.3). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-048` | Purchase prompts (N/A) | `EQ-10` | PASS (design) | No purchase prompt, store entry, upsell, bundle or parent-gated external link exists in-game (`screens-and-ui.md` N/A-01/N/A-05). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-049` | Energy / lives / timers (N/A) | `EQ-07` | PASS (design) | No energy, lives, cooldowns, timers, daily limits or away penalties exist (`mechanics.md` §1; `economy.md` §6). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-050` | Premium one-off price / store | `EQ-18` | PASS (design) | No child-targeted pressure, no fake discount, no limited-time offer, no purchase prompt inside game; store copy states no ads/IAP (`release-legal.md` §3, §5.3). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-051` | SCR-POPUP-06 / 07 Error recovery + toasts | `EQ-06` | PASS (design) | Blame-free copy: 'Something didn't load — your other saves are safe.'; save toast 'Couldn't save yet — your last save is safe'; never blames player or exposes raw errors (`screens-and-ui.md` §7.26–7.27). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-052` | Pause / Quit / Focus loss | `EQ-08` | PASS (design) | Pause/Quit to Hub/Exit always available; draft and progress saved; auto-pause on focus loss; no progress lost by stopping (`screens-and-ui.md` §7.21; `TC-A11Y-019`). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-053` | Debug/cheat menu (dev only) | `EQ-04` | PASS (design) | Cheats exist only in editor/dev builds to test content; CI scan and manual check strip them from release; no player-facing cheat, purchase or pay-to-win path (`technical-plan.md` §9; `TC-REL-005`). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-054` | Store copy / screenshots / trailer | `EQ-03` | PASS (design) | Copy and captures are truthful, real gameplay only; no fake scarcity, countdown, awards or review claims; price is not in-game pressure (`release-legal.md` §3). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-055` | Store promise and feature list | `EQ-21` | PASS (design) | 'No timers, no fail states, no purchases' matches the design; all 16 requests and both endings ship at launch; no hidden monetization; player can be glad tomorrow (`release-legal.md` §3; `profile.md` Thank You Test). | N/A — no fix required | Design PASS; runtime re-audit HOLD |
| `ETH-056` | Whole game — Thank You Test | `EQ-21` | PASS (design) | A player is asked only to listen, understand and brew; there is no spend, FOMO, guilt, ad or notification pressure, and every session ends at a clean save point. The honest answer is yes at design; confirmed only by Round 1/2 playtests (`TC-PT-004`, `OQ-006`). | N/A — no fix required | Design PASS; runtime re-audit HOLD |

## 2. EQ coverage

| Question ID | Check (owner: `references/ethics.md`) | Audit rows | Design coverage |
|---|---|---|---|
| `EQ-01` | Rewards from skill, time or discovery, never payment or pure luck | `ETH-001`, `ETH-003`, `ETH-030` | PASS (design) |
| `EQ-02` | No visual or mechanic imitates gambling | `ETH-029` | PASS (design) |
| `EQ-03` | Countdowns, scarcity and previews are real and truthful | `ETH-002`, `ETH-021`, `ETH-034`, `ETH-054` | PASS (design) |
| `EQ-04` | Difficulty fair, no spike to sell help, no pay-to-win | `ETH-004`, `ETH-009`, `ETH-018`, `ETH-028`, `ETH-053` | PASS (design) |
| `EQ-05` | Free player can finish the whole game without a purchase | `ETH-005`, `ETH-047` | PASS (design) |
| `EQ-06` | All copy free of guilt, shame, scolding and over-promising | `ETH-006`, `ETH-007`, `ETH-012`, `ETH-016`, `ETH-027`, `ETH-051` | PASS (design) |
| `EQ-07` | Missing a day costs only a small recoverable bonus; no away penalty | `ETH-042`, `ETH-044`, `ETH-049` | PASS (design) |
| `EQ-08` | Clear stopping point at the end of each level/session | `ETH-013`, `ETH-015`, `ETH-033`, `ETH-037`, `ETH-052` | PASS (design) |
| `EQ-09` | Near-miss feedback truthful, skill-based, never chance/payment | `ETH-008` | PASS (design) |
| `EQ-10` | Gameplay, tutorial and failure screens free of purchase prompts | `ETH-011`, `ETH-022`, `ETH-035`, `ETH-048` | PASS (design) |
| `EQ-11` | Every ad opt-in or at a natural break within caps (none exist) | `ETH-045` | PASS (design) |
| `EQ-12` | Tutorial free of all ads including rewarded offers; child-safe | `ETH-017`, `ETH-023` | PASS (design) |
| `EQ-13` | Lose screen free of interstitials/purchase prompts, Retry primary | `ETH-036` | PASS (design) |
| `EQ-14` | Rewarded continue optional, secondary, once per level, free alternative | `ETH-046` | PASS (design) |
| `EQ-15` | Paid hints optional shop convenience only, never required/prompted | `ETH-010` | PASS (design) |
| `EQ-16` | Mechanic satisfies a need rather than frustrating one | `ETH-014`, `ETH-019`, `ETH-025` | PASS (design) |
| `EQ-17` | Notifications opt-in, rare, useful, free of shame/guilt | `ETH-043` | PASS (design) |
| `EQ-18` | No child pressure to spend, share data or feel social pressure | `ETH-041`, `ETH-050` | PASS (design) |
| `EQ-19` | Sound-off, reduced-motion, colourblind-safe and photosensitivity modes complete | `ETH-024`, `ETH-031`, `ETH-038` | PASS (design) |
| `EQ-20` | Ads and analytics gated by consent; reject as easy as accept | `ETH-039`, `ETH-040` | PASS (design) |
| `EQ-21` | Player would be glad tomorrow that they played (Thank You Test) | `ETH-020`, `ETH-026`, `ETH-032`, `ETH-055`, `ETH-056` | PASS (design) |

## 3. N/A feature confirmation

| Feature class | Status | Evidence / reason |
|---|---|---|
| Ads (rewarded, interstitial, banner, sponsorship) | N/A — none exist | `module-activation.md`; pre-launch screen inventory `N/A-02`; `monetization.md` is not created (absent by design) |
| IAP / purchases / subscriptions / DLC / currencies | N/A — none exist | `economy.md` §2; `release-legal.md` §5.3; `N/A-01` in screen inventory |
| Daily rewards / streaks / events / notifications | N/A — none exist | `module-activation.md`; `economy.md` §6; `N/A-03`/`N/A-06` |
| Rate prompt / parent gate / external links | N/A — none exist | `N/A-04`/`N/A-05` in screen inventory |
| Multiplayer / chat / UGC / leaderboards | N/A — none exist | Single-player offline design; no network module |

## 4. Thank You Test

**Question:** *Would the player be glad tomorrow that they played and that they spent what they spent?*

**Design answer: yes.** The player is never asked to spend beyond the single purchase (no in-game purchases exist), never pressured by a timer, streak, ad, notification or guilt copy, and can stop at any Summary, Chapter Card, Hub or Journal. Each request offers a fair insight, a kind customer story, and a visible small change in the world; both endings are warm and replayable. This answer is a design judgment, not a measured result; it is tested with the Thank You Test in Round 1 and Round 2 playtests (`TC-ETH-003`, `TC-PT-004`) and is `HOLD` until then.

## 5. Audit rules and re-audit plan

- Every row above is **PASS (design)**; there are **zero open FIX rows**. If any feature, screen, copy, price, analytics event or content unit changes, the affected rows must be re-audited before release.
- **Re-audit triggers:** any new mechanic, screen, store copy, analytics event, permission, content beat, generated asset policy or business-model change; any release candidate build; any playtest safety/fairness complaint.
- **Release-candidate re-audit (HOLD, owner: product owner + QA, by M5/M6):** re-run all 60 rows against the built game, attach test IDs/evidence, confirm zero open FIX, and record the date/owner. `TC-ETH-001`–`005` cover the audit, forbidden features, Thank You Test, consent and endings.
- **Compliance summary:** no paid randomness, no gambling look-alikes, no fake urgency/scarcity, no pay-to-win, no paywall, no guilt/shame, no away penalty, clear stopping points, truthful feedback, no purchase prompts in play/tutorial/soft-fizzle, no ads (so no ad gates), child-safe family content, complete accessibility design, real opt-in consent, and no guaranteed retention/revenue/addiction claims.

