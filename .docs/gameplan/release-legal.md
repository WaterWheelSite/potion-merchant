# Release, Legal and Production — Potion Merchant

Owner: `modules/release-and-legal.md` · Version 1.0.0 · Preset: **Standard** (checklist-level package; not a Full-production sign-off pack).
**Status: HOLD — verification and legal/policy sign-off pending.** This file is a complete Standard checklist and production plan; it does not claim that a build exists, that legal review is complete, that trademark clearance was obtained, or that platform policies were re-verified live. Every platform-specific rule must be re-checked at beta and submission ("verify current platform policy").

## 1. Policy register summary

The full register with source URLs, dates, owners and next review is `registers/policy-register.md` (`POL-001`–`POL-011`). Summary of the rules used in this package:

| POL ID | Platform / area | Rule used | Conservative value in this package | Status |
|---|---|---|---|---|
| `POL-001` | Steam store pages and assets | Capsule, screenshot, trailer, description field limits and content rules change; verify current Steamworks documentation | Masters per `asset-engine.md`; 6 real screenshots; 25 s trailer; no text baked in capsules; sizes re-checked at submission | URL recorded 2026-12-30; live re-check **HOLD** before beta/submission |
| `POL-002` | Steam Deck compatibility | Deck Verified criteria include input, text legibility, performance; verify current | 1280x800 default, 30 FPS floor, full gamepad flow, text 100–150%, 30-min soak | URL recorded; live re-check **HOLD** |
| `POL-003` | Steam AI-content disclosure | Stores require disclosure of pre-generated and live-generated AI content; verify current | Inventory every generated image/audio candidate with tool/provider where used; human review; no live-generated runtime content | URL recorded; disclosure draft **HOLD** until assets finalized |
| `POL-004` | Steam review/build rules | Builds must be playable, store page accurate, no misleading content; verify current | No guaranteed claims, real gameplay captures, truthful feature list, no demo-only content sold as base | URL recorded; live re-check **HOLD** |
| `POL-005` | ESRB rating | Target E10+; content descriptors from questionnaire; verify current | Family-friendly 10+, mild themes only (grief/loss handled gently); no violence, blood, language, sexual content, gambling, online, purchases or ads | Questionnaire not submitted — **HOLD** |
| `POL-006` | PEGI rating | Target PEGI 7; verify current | Same content as above; no scary/horror content; verify with PEGI/IARC questionnaire | Questionnaire not submitted — **HOLD** |
| `POL-007` | IARC questionnaire (where applicable) | Use the platform's current age-rating questionnaire; verify | Answer honestly: mild themes, no ads/IAP, no UGC, no online, data collection off by default | Not submitted — **HOLD** |
| `POL-008` | GDPR (EU/EEA) | Consent must be freely given, specific, informed, unambiguous; withdrawal as easy as giving; data minimisation; verify current | Analytics Off by default, opt-in, anonymous UUID + gameplay events only, no PII, withdrawal clears queue, 13-month retention | Legal review **HOLD** |
| `POL-009` | COPPA (US children) | No personal information from children without verifiable parental consent; verify current | No accounts, ads, purchases, social/UGC; analytics Off by default and anonymous; same protections for all players | Legal review **HOLD** |
| `POL-010` | CCPA/CPRA (California) | Notice at collection, opt-out of sale/share, deletion/access rights; verify current | No sale or sharing; no PII; local data deletion via Settings/uninstall; privacy contact to be published | Legal review **HOLD** |
| `POL-011` | WCAG 2.2 AA (UI alignment) | Contrast, focus, keyboard, text scaling, no flashing; verify current | 4.5:1 text, 3:1 large/UI, keyboard/gamepad parity, 150% text, ≤3 flashes/s, reduced motion, sound-off | Implemented as design rules; runtime verification **HOLD** |

No ad, IAP, subscription, notification, analytics-vendor, Unity Asset Store or third-party runtime SDK is planned beyond Unity packages; if any is added, new `POL` rows and a `DEC` entry are required before use.

## 2. Production plan and scope

### 2.1 MVP scope (launch 1.0)

- **Content:** 4 chapters × 3 main requests (12) + 4 optional Echo Requests (16 total); 25 ingredients; 5 locations (`SITE-01`–`SITE-04`, `SITE-05` finale) + shop hub; 40 story beats; 8 Echo Shards; 2 endings + epilogue; Journal (requests, ingredients, story/echoes, final-choice replay).
- **Modes/screens:** all 27 defined screens/popups/overlays; 3 local save slots + global settings; tutorial and How to Play; free hints (3 tiers) + gentle assist; fizzle recovery; pause/quit; credits.
- **Platform:** Windows 10/11 x64 via Steam; Steam Deck Verified target (1280x800, gamepad); keyboard/mouse + gamepad; offline single-player.
- **Business model:** premium one-off; no ads, IAP, DLC, subscription, live ops or daily loop. Optional opt-in analytics; if no compliant endpoint is approved by M5, ship with no-op sink and the consent screen still present for future use (still fully playable).
- **Accessibility:** all `A11Y-01`–`20` features: keyboard/gamepad-only play, colourblind-safe palette + shapes, high contrast, 150% text, reduced motion, hold-free Listen, sound-off completion, screen-reader labels, haptics toggle, captions/text-first story.
- **Localization:** English launch only, all strings keyed, 40% expansion/140% pseudo-loc passed, OFL fonts.
- **Art/audio:** reviewed, approved versions of the 231 visual asset rows (47 env, 43 character poses, 25 ingredients, 20 objects, 7 VFX atlases, 86 UI, 3 store) and all audio; zero `TEMP-ASSET`; full `asset-engine.md` coverage.

### 2.2 Cut list (out of MVP, why)

| Cut item | Reason | Revisit condition |
|---|---|---|
| Additional Echo Requests beyond 4 | Content scope for a small team; 4 already cover Relax/Bonus/Echo/Expert | Free post-launch Echo Tales only if quality/QA capacity exists |
| Voice-over | Text-first design; VO multiplies localization/audio cost and accessibility captions | Not planned |
| Additional launch languages / RTL | English-only launch; RTL needs dedicated layout/mirroring pass | Post-launch based on sales and localization budget |
| Steam achievements / trading cards / leaderboards | Not needed for core experience; avoids competitive pressure and extra platform QA | Optional post-launch if they add delight without FOMO |
| Cloud saves / accounts | Local 3-slot saves suffice; offline-premium promise; no account data | Optional platform-native cloud backup only, no accounts |
| Photo mode / cosmetic shop / extra outfits | Not part of the story promise; shop is narrative fiction, not a store | Out |
| Animated character portraits beyond the 6 generated sheets | Procedural pose sprites already cover all speakers; scope control | If playtest shows stiffness, add sheets in post-launch |
| Cinemachine / advanced camera rig | Custom `CameraRig` is simpler for four parallax layers | Only if camera work becomes a bottleneck |
| Mobile / web / console ports | Not in launch platform axis | Separate platform decision and budget |
| Achievement/rating prompt, notifications, daily gifts | Ethics and design: no pressure, no return-visit loop | Not planned |
| NPC voice names / extra festival cosmetics | Nice-to-have; paper dolls already exist for base project | Post-launch if useful |

### 2.3 Roles and responsibilities (RACI-style, small team)

| Role | Deliverables | Approval authority | `ASM-016` allocation |
|---|---|---|---|
| Product owner / designer / writer (also business owner) | Game vision, content JSON, story/hints, decisions, store copy, community/support, final scope | Final scope, cuts, launch go/no-go, budget | Full-time, 26 weeks (`ASM`) |
| Unity developer / tech lead | Architecture, implementation, save system, build/CI, performance, analytics wrapper, accessibility systems | Technical sign-off, build artifacts, rollback | Full-time, 26 weeks (`ASM`) |
| 2D artist / UI designer | Environment/character/ingredient/object/UI art batches, asset review, store art, screenshot composition | Art acceptance against `art-assets.md` | 18–20 weeks (`ASM`) |
| Audio designer (contract) | SFX, music, mix, loudness QA, loop seams, sound-off substitutes | Audio acceptance against `animation-audio.md` | 4–6 weeks part-time (`ASM`) |
| QA lead (contract or shared) | Test plan execution, device matrix, smoke, playtests, defect tracking | Test pass/fail evidence, release QA sign-off | 6 weeks (`ASM`) |
| Legal/privacy reviewer (owner/advisor) | Privacy policy, terms, age-rating questionnaire, licence/IP review, platform policy check | Legal/privacy sign-off; launch block on unresolved P0 legal risk | 3–5 days (`ASM`) |
| Accessibility reviewer (QA or external) | Keyboard/gamepad/sound-off/reduced-motion/screen-reader/150% passes, colourblind review | Accessibility sign-off | 3–5 days (`ASM`) |

### 2.4 Milestones (all durations `ASM`; start 2026-12-30)

| Milestone | Target date | Deliverables | Exit criteria | Dependencies |
|---|---|---|---|---|
| **M0 — Design baseline complete** | 2026-12-30 | This repository: all Standard deliverables, registers, data, 360 asset prompts, validators | `validate_content.py` PASS (16/16, 8 samples); `validate_package.py` PASS; traceability complete; **design package signed off by owner (pending)** | User brief, skill references |
| **M0.5 — Prototype (Gate 4)** | 2027-01-13 (2 build days + 5 test days) | Unity greybox/placeholder prototype: Hub + SITE-01 + LVL-01-01 + LVL-01-02, hints, fizzle, pause/save | Gate 4 pass test with 5 target players (or REVISE + re-test); no P0 blockers | Unity project bootstrap, `TEMP-ASSET-001`–`012` |
| **M2 — Vertical slice** | 2027-02-10 (weeks 2–5) | Boot/Menu/Hub/Craft/Summary/Journal/Pause/Settings/Consent; SITE-01 + SITE-02; LVL-01-01..02-03 (6 requests); save system + migrations; first reviewed art/audio batches; CI + build pipeline | All M2 systems implemented; EditMode/PlayMode suites pass; first 2 asset batches approved; 30-min soak on slice; keyboard/gamepad/sound-off slice pass | Prototype PASS; Unity baseline locked; analytics endpoint decision |
| **M3 — Content complete** | 2027-05-05 (weeks 6–17) | All 16 requests, SITE-03/04/05, 47 env layers, 43 character poses, 25 ingredients, 20 objects, 7 VFX atlases, 86 UI files, 101 SFX variants, 15 music cues, all screens/overlays, both endings, final art/audio review | Content lock: all requests playable; all art/audio approved or replacement list closed; zero `TEMP-ASSET`; localization keys complete; package validators PASS; no open P0/P1 design gap | M2; asset generation/review capacity |
| **M4 — Beta + Round 2** | 2027-06-02 (weeks 18–21) | Feature/content complete beta; Round 2 playtest (5–8 players incl. accessibility); full device/performance/soak; accessibility passes; legal/policy re-check; store captures; save migration final | Round 2 thresholds met or fixes re-tested; 0 open P0/P1; all accessibility passes; policy rows re-verified; privacy/licence/IP review signed | M3; QA/accessibility/legal availability |
| **M5 — RC + closed Steam Playtest** | 2027-06-23 (weeks 22–25, 2–3 week playtest) | Release candidate build; Steam store page draft; closed Steam Playtest 30–50 players (2–3 weeks); store assets/copy final; 90-day plan ready | Playtest gates met (or Tune/Fix loop closed); Steam page review ready; RC smoke + soak pass; rollback/kill switch tested; owner go/no-go | M4; Steamworks account/store page setup |
| **M6 — Launch** | 2027-06-30 (week 26) | Public Windows/Steam Deck release v1.0.0; launch notes; support workflow live | Store page live, build deployed, no open P0/P1, launch checklist complete, rollback plan live | M5 go; store review approved |
| **M7 — Post-launch 90 days** | 2027-09-28 | Hotfixes, tuning from evidence, optional free Echo Tales (if any), reviews/support | Stability/satisfaction review; update rollback verified; documented outcomes | Launch |

The 26-week schedule is an assumption (`ASM-016`) for a small team; any slip is recorded in the Decision Log. **Production build work must not start before Gate 4 prototype PASS and owner design sign-off** (build-start gate, §2.6).

### 2.5 Work breakdown, budget and cadence

- **Content pipeline:** each request goes through JSON authoring → `validate_content.py` → human play check → in-engine check → QA smoke; art/audio go through prompt → candidate → human review → import → in-engine check → approve/replace; tests are added/updated before closing a feature.
- **Communication cadence:** weekly 30-minute build review (owner, dev, artist, QA); async Decision Log updates; milestone gate reviews with written evidence; QA/defect triage twice weekly in production; no meeting required for small copy/layout fixes.
- **Document change control:** changes to rules, numbers, IDs, content or scope update the owning section + affected registers/tests + `GAME-DESIGN.md` rebuild; scope changes after sign-off go to `registers/decision-log.md` and trigger re-validation.
- **Tooling:** Git, Unity 6.3 LTS, Python 3.11+ validators, Addressables, Unity Test Framework; optional org `unity-publishing-pipeline` configured for build audit.

**Budget / cost assumptions (`ASM`; no vendor quotes obtained — verify before committing):**

| Cost line | Assumed quantity (`ASM`) | Notes |
|---|---|---|
| Product/design/writing | 130 person-days (26 weeks FT) | Owner time; opportunity cost not cash if self-performed |
| Unity development | 130 person-days (26 weeks FT) | Includes tools, save, CI, accessibility, performance |
| Art/UI | 90 person-days (18 weeks) | Generated candidates + human review/fix; excludes expensive bespoke illustration commissions |
| Audio (contract) | 25 person-days | Original SFX/music mix, loudness QA, revisions |
| QA + accessibility review (contract) | 30 person-days | Automated/manual test runs, device matrix, playtests, accessibility pass |
| Legal/privacy/IP review | 3–5 days advisor | Privacy policy, age questionnaire, licence/trademark check |
| External cash — store fee | Steam Direct fee (verify current `POL-001`) | One-time recoupable fee |
| External cash — tools/hardware | QA devices incl. Steam Deck + Windows test PC; font/audio tools | Reuse existing hardware where possible; verify prices |
| External cash — audio/fonts | Fonts $0 (OFL); audio commissioning or generated+review | Record all licences |
| External cash — contingency | 15% of external cash lines | Scope/hardware/policy changes |
| **Total external cash estimate** | **≈$1,500–$7,000 excluding salaries** (`ASM`, verify vendor quotes and Steam fee) | Dominated by hardware/test device and audio; no user-acquisition spend planned for a premium PC launch |
| **People effort estimate** | **≈410 person-days** (`ASM`) | ≈ 82 person-weeks; parallelizable to 26 calendar weeks by the RACI above |

No paid user acquisition, ads, influencers or wishlist-farming spend is assumed. Any store promotion must follow policy and truthfulness rules.

### 2.6 Build-start gate

Production (M2+) starts only when:
1. Owner signs off the design baseline (`GAME-DESIGN.md`, decisions, scope).
2. Gate 4 prototype test meets thresholds (or a documented `REVISE` fix round is passed).
3. All P0/P1 design gaps are closed; remaining open questions have owners and dates.
4. Unity project baseline, content JSON copy, and CI skeleton exist.
5. Analytics endpoint decision is made (compliant opt-in endpoint or no-op sink).

### 2.7 Risk register summary (full 16 rows in `registers/risk-register.md`)

| Risk ID | Risk | Category | Likelihood | Impact | Early warning | Mitigation / response | Owner |
|---|---|---|---|---|---|---|---|
| `RSK-001` | Resonance Crafting becomes a trivial checklist or opaque guessing game; preview gives away minimality | Design | Medium | High | First-brew 3-Drop far from targets; fizzle >35%; playtest confusion | Preview never shows clean/minimal; live status + 3-tier hints; prototype test before content scale; tune distractor sets | Designer |
| `RSK-002` | Rule engine/UI mismatch or deterministic defects across 16 requests | Technical | Medium | High | Any Preview vs Decant disagreement; validator/engine drift | One pure C# evaluator used by UI, hints and tests; no second implementation; Python validator + C# fixtures; 100-run hash | Tech lead |
| `RSK-003` | Tutorial or icon language confuses players (Essence/Temper/forbidden) | UX | Medium | High | Tutorial completion <85%; high fizzle in 01-01..01-03 | Shape + label + colour redundancy; live status; How to Play; Round 1/2 testing; rewrite prompts | Designer + UX |
| `RSK-004` | Story tone slips into guilt/shame or Orrin becomes a cartoon villain | Narrative / Ethics | Low | High | Playtest "unkind/pressured" comments; copy scan failures | Narrative review against 10+ tone rules; forbidden-phrase scan; empathy beat for Orrin; both endings warm | Writer |
| `RSK-005` | Final choice feels like a trick or players think one ending is "correct" | Design / Narrative | Medium | Medium | Playtest confusion; reviews mention "fake choice" | Equal cards, no default/recommended/timer, explicit confirm, replayable, epilogue adapts; test in Round 2 | Designer + Writer |
| `RSK-006` | 2.5D layered scenes + UI exceed memory/draw-call budgets on Steam Deck | Technical / Performance | Medium | High | FPS <30, memory >1.5 GB, texture >280 MB in vertical slice | 4 layers only, per-site Addressables groups, BC7, pooled VFX, 2560x1440 runtime env, `reduce_particles`; measure at M2 and M4 | Tech lead |
| `RSK-007` | Generated art/audio is inconsistent, poor quality or creates licence/AI-disclosure problems | Art / Legal | High | Medium | Rejection rate high; off-model characters; missing provenance | Human review gates; shared style anchors; batch-by-family regeneration; record tool/provider/licence; replace failures; no asset ships unreviewed | Artist + Owner |
| `RSK-008` | Scope too large for 26 weeks/small team (16 requests, 47 env, 43 characters, 15 music cues) | Production | Medium | High | M2/M3 slip >1 week; review backlog >2 days | Cut list ready; vertical slice first; procedural animation for non-key characters; re-scope Echo content before lowering core quality | Product owner |
| `RSK-009` | Save corruption, migration error or draft loss | Technical | Low | High | Save tests failing; player reports lost progress | Atomic write + `.bak` + CRC + migration fixtures + fault injection; never auto-delete; QA tournament on save paths | Tech lead |
| `RSK-010` | Accessibility/localization defect reaches release (contrast, sound-off gate, text clipping, focus trap) | Accessibility | Medium | High | Failed A11Y test; keyboard/gamepad blockers; 150% overflow | Accessibility tests per build; independent reviewer; 150%/pseudo-loc in CI where possible; block release on P0/P1 A11Y | QA lead |
| `RSK-011` | Store/policy/age-rating/analytics consent issue blocks or delays launch | Legal / Platform | Medium | High | Policy rows stale; questionnaire mismatch; privacy review open | Re-verify POL rows at beta/submission; legal review before store page; privacy policy/data inventory ready; conservative consent defaults | Owner + Legal |
| `RSK-012` | Content feels repetitive (same brew loop 16 times) or excursions feel like filler | Design | Medium | Medium | Playtest boredom after 3–4 requests; session cut short | New idea cadence, varied customers/tones, optional Echoes, short excursions, story mystery momentum; Round 2 pacing review | Designer |
| `RSK-013` | Audio/music quality or loudness fails; loops click; generated audio feels generic | Audio | Medium | Medium | Loudness measurements off; playtest mute requests; loop seams audible | Commission/curate original score; loudness QA; loop seam tests; replace weak cues; audio never gates play | Audio designer |
| `RSK-014` | Steam Deck compatibility review fails (text too small, controller flow gap, performance) | Platform | Medium | Medium | Deck test fails any Verified check | 1280x800 defaults, full gamepad flow, 30 FPS floor, 150% text support, 30-min soak; fix before submission | Tech lead + QA |
| `RSK-015` | Title/trademark similarity or store copy claim issue | Legal | Medium | Medium | Clearance search finds conflict; reviews flag misleading copy | Formal trademark/store search before store page (OQ-001); differentiate on mechanics; truthful copy, no guaranteed claims; rename if needed | Owner + Legal |
| `RSK-016` | Analytics misconfigured (events before consent, PII leak, queue bloat) | Privacy / Technical | Low | High | Tests fail; queue >500; payload scan finds forbidden field | No-op sink until consent; schema allow-list; consent/withdraw tests; PII scan; analytics never blocks play; endpoint optional | Tech lead |

### 2.8 Open questions and decision log

- **Open questions (`OQ-001`–`OQ-008`):** title/trademark clearance; exact Unity 6000.3 patch at project start; Steam Deck verification timing and Proton vs Linux build; AI-content disclosure policy review; accessibility assistive-tech test round; prototype test results; release legal/policy sign-off; support contact/privacy policy publication. Owners and dates are in `registers/open-questions.md`.
- **Decision log (`DEC-001`–`DEC-018`):** in `registers/decision-log.md`; highlights: Standard preset, Resonance Crafting rule, no fail/no currency/non-consumable ingredients, 16 requests/8 samples, Orrin=Curator + two equal endings, PC/Steam+Deck premium, layered 2D 2.5D look, free hints/assist, opt-in analytics, English launch, finale special-case/replay, QA/a11y baseline, reuse decisions, prototype scope, honest HOLD gates.

### 2.9 Documentation handoff and sign-off

| Role | Name / owner | Decision | Date | Exceptions with owner |
|---|---|---|---|---|
| Product owner / designer | Owner (user) | Design baseline prepared; **sign-off pending** | 2026-12-30 (package); sign-off date open | None recorded |
| Tech lead / Unity developer | To be assigned | Technical plan prepared; **sign-off pending** | — | Unity project not yet created; performance budgets `ASM` |
| Art / UI lead | To be assigned | Art direction/prompt pack ready; **approval of candidates pending** | — | All generated assets are candidates |
| QA lead | To be assigned | Test plan ready; **execution pending** | — | No build exists; Gate 4/6 `HOLD` |
| Legal / privacy reviewer | To be assigned | Checklist/data inventory ready; **review pending** | — | Policy rows live re-check, trademark search, privacy policy publication |

**Handoff statement:** this repository is the complete Standard design and implementation-plan package. It is not a playable build, not a legal opinion, and not a release sign-off. Next actions are in `PROGRESS.md`.

## 3. Store and launch assets

All sizes/counts must be re-verified against current Steamworks documentation (`POL-001`, `POL-004`); values below are planning targets, not claimed current limits.

| Platform | App icon | Cover / capsule | Screenshots | Video | Short / long description | Keywords / category | Age rating | Submission notes |
|---|---|---|---|---|---|---|---|---|
| Windows (Steam) | `AST-UI-015-icon` 512x512 PNG | `AST-STORE-001` 1920x1080 cover; `AST-STORE-002` 1232x706 capsule master + required crops verified current | 6 real 1920x1080 captures `AST-SHOT-001`–`006` | 25 s real-capture trailer `AST-VIDEO-001`, 1920x1080 30 fps H.264; optional | Short description ≤300 characters target (verify limit); long description ~180–230 words | Steam tags: Adventure, Casual, Story Rich, Puzzle, Cozy, Point & Click, Fantasy, Relaxing; category Adventure/Casual (verify) | E10+ / PEGI 7 target; questionnaire pending | Offline single-player; no ads/IAP; no online features; privacy URL + support contact required before page review |
| Steam Deck | Same icon/art | Uses library capsule family | Same real captures (1280x800 capture allowed if clearly from Deck; verify) | Same trailer | Same copy | Same | Same | Verified target: 1280x800 default, gamepad-only flow, 30 FPS floor, 150% text, 30-min soak; re-check `POL-002` |

**Store copy draft (English; no guaranteed retention/revenue/addiction claims; no fake urgency; real gameplay only):**

- **Short description (218 characters):** "A cozy 2.5D storybook adventure. Listen to impossible problems, gather fragments of extraordinary experiences, and brew the one small potion that helps. No timers. No fail states. No purchases."
- **Long description (≈205 words):** "Milo inherits The Wayward Bottle, a crooked apothecary between the human town of Hollowmere and the realm called The Between. His customers do not need healing potions. A grovekeeper wants her dying forest to remember how to grow. A retired clockmaker wants to remember the boy who dreamed a paper boat. A frozen village needs warmth, and a lonely giant wants to know what laughter is for. Ingredients here are not herbs and minerals: they are pieces of extraordinary experiences — the first rain before it touched the ground, dust from a sleeping moon's shadow, a dragon's last sigh, laughter left in theatre rafters. Read each Impossible Request. Choose two or three ingredients so their Essences cover the need, match the Temper, and leave out what would harm it. Watch the Resonance Ring, experiment freely, and brew at your own pace: there are no timers, no fail states, no currency and nothing to buy. Every valid potion helps someone, and finding the cleanest, smallest recipe earns the brightest Dewdrop seal. As Milo serves more customers, the shop's previous owner — the legendary First Merchant — leaves letters that point toward a fading realm and a final, shared choice."
- **Feature bullets:** (1) *Brew impossible remedies from experience* — combine 2–3 fragments of extraordinary experiences by Essence, Temper and forbidden notes. (2) *One request, many right answers* — any valid brew helps; finding the clean minimal pair earns 3 Dewdrops. (3) *A shop that comes back to life* — restore a rain garden, moon loft library, ember hearth lab and long-table map room. (4) *Explore a 2.5D storybook world* — five handcrafted side-view locations in painted parallax layers. (5) *Kind, unhurried, complete* — no timers, no fail screens, no currency, no ads, no purchases; free hints always. (6) *Two equal endings* — answer the First Merchant's question your way and replay the other ending from the Journal.
- **What's New template:** "Patch <version> (<date>) — New: <one short truthful line>. Fixed: <specific player-facing fixes>. Thank you for playing; please report issues to <support contact>."
- **Differentiation (truthful):** story-first potion adventure with no shop-management economy, no recipe grinding and no fail states; the signature mechanic is Essence/Temper/forbidden resonance on experience fragments, and the climax is a shared value choice, not a power upgrade. Do not name or disparage competitors; do not claim "first" or "unique" without clearance.
- **Trademark/similarity summary:** working title "Potion Merchant — The Apothecary of Impossible Things"; formal trademark and store-similarity search **pending (`OQ-001`)**; art/characters/names are original to this project; no existing IP, copied assets or music. **Do not publish the store page before clearance.**

**Screenshot plan (6, 1920x1080 real captures, no misleading staging):**

| # | Capture | Caption (overlay, not baked into game) | Feature proved | Asset |
|---|---|---|---|---|
| 1 | Restored shop hub with Rain Garden + Moon Loft + Brindle, next-request chip visible | "A shop between two worlds — and it remembers you." | 2.5D hub and restoration | `AST-SHOT-001` |
| 2 | Crafting Lab on LVL-03-03 (Ticklish Breeze + Snowblanket in slots, Ring showing Mirth/Warmth, Cool 2, no forbidden, valid) | "Choose fragments by Essence and Temper. Find the smallest right answer." | Resonance Crafting + Ring + 3 Dewdrop potential (real state) | `AST-SHOT-002` |
| 3 | SITE-01 Restored, Milo listening at the cloud-orchard trace (progress bar 75%) | "Listen to what a place remembers." | 2.5D excursion + hold Listen | `AST-SHOT-003` |
| 4 | Morrow's laugh outcome vignette (floating isles blooming), Summary not yet covering the art | "Some bottles change an afternoon. Some change a village." | Reaction vignette / outcome art | `AST-SHOT-004` |
| 5 | Journal Requests tab with several completed recipes and visible Dewdrop seals and 'Recipe' pages (no spoilers of finale) | "Every ingredient has a story. Every recipe is yours to keep." | Journal + seals + no currency UI | `AST-SHOT-005` |
| 6 | Final choice `SCR-STORY-05` showing both equal cards, neither selected | "Two ways to share a world. You decide." | Equal final choice, no default | `AST-SHOT-006` |

**Preview video storyboard (25 s, real gameplay capture + on-screen text added in edit; no fake gameplay or awards):**

| Time | Visual (real capture) | On-screen text (added in edit) | Audio / music | Purpose |
|---|---|---|---|---|
| 0:00–0:03 | Macro of First Rain pouring into the copper alembic, drop catches top-left light; quick cut to Milo's face | "Every ingredient has a story." | `MUS-004` opening + `SFX-CRAFT-004` pour | Hook in first 3 s |
| 0:03–0:08 | Hub restored; Willa's Request Card opens; text is readable for 2 s | "Some problems magic can't fix." | `MUS-004` continues, `SFX-UI-005` | Premise and tone |
| 0:08–0:14 | Crafting Lab: Ticklish Breeze + Snowblanket placed, Ring previews, Decant, 3-Dewdrop halo | "Combine what experiences carry." | `SFX-CRAFT-001/002/011`, quiet dip, `SFX-RWD-005` | Signature mechanic and reward |
| 0:14–0:19 | SITE-01 Restored: Milo walks, holds Listen at the cloud orchard, Bottle of First Rain gathered | "Listen. Gather. Bring it home." | `MUS-004`, `SFX-EXP-002/003` | 2.5D exploration |
| 0:19–0:23 | Morrow laughs, theatre roof lifts, floating isles bloom; quick cut to Rain Garden + Moon Loft + Ember Lab overlays | "No timers. No fail states. No purchases." | `MUS-008` swell + `SFX-RWD-006` | Emotional payoff + honest promise |
| 0:23–0:25 | Logo `AST-UI-015-logo` on ink background, shop exterior at dusk | "Potion Merchant — Out now on Steam." (only after launch) | `MUS-015` brief cadence | Call to action; no fake reviews/awards |

**Store/launch asset checklist:** `AST-UI-015-icon`, `AST-STORE-001`–`003`, `AST-SHOT-001`–`006` real captures, `AST-VIDEO-001` capture, logo `AST-UI-015-logo`, store copy above, privacy policy URL, support contact, age questionnaire answers, AI-content disclosure inventory; localized store metadata N/A (English launch). All in `asset-engine.md` / `release-legal.md`; screenshots must be recaptured from the final build at beta.

## 4. Soft launch / closed playtest and launch/update checklist

**Closed Steam Playtest (Standard substitute for geo soft launch; 2–4 weeks, target 2–3 weeks / 30–50 players, `ASM`):** invite via Steam Playtest page or closed key batch; collect in-game opt-in analytics (aggregate) + short post-session survey (Thank You Test, fairness 1–5, clarity, bugs); no ads/IAP metrics exist. Exit criteria: at least 25 completed survey responses (`ASM`, verify feasibility), zero open P0/P1, crash-free ≥99.5%, tutorial completion ≥85%, first request completion ≥90%, request completion ≥90%, Thank You Yes ≥80%, fairness ≥4/5, no request with fizzle >40% without a documented fix; performance within budgets on tester hardware; accessibility testers report no blocker. Decision gates:

| Gate | Decision | Trigger (`ASM`) |
|---|---|---|
| Proceed | Launch on schedule | All exit criteria met |
| Tune | 1–2 week fix window | One or two non-blocking metrics slightly below target (e.g., tutorial 80–84%); fix copy/UX and re-check sample |
| Fix | Delay launch until fixed | Any P0/P1; request completion <85%; crash-free <99.5%; fairness median <4; Thank You <70% |
| Stop | Do not launch; redesign | Core fun/fairness fails after two fix rounds or budget exhausted |

**Launch/update checklist:** all store assets in required formats, screenshots recaptured from RC, copy proofread and truthful, privacy policy + terms + support URL live, consent flow tested, age questionnaire submitted and rating received, data safety/privacy disclosures accurate, AI-content disclosure submitted per current policy, Steam Deck check submitted, store page review passed, RC smoke + soak + device passes, rollback/kill switches tested, support/FAQ/incident process ready, press kit optional (real captures only), launch notes and known issues written, no open P0/P1.

## 5. Legal, privacy and compliance

### 5.1 Age rating and content descriptors

- **Target audience:** 10+ / family-friendly; reading age 10+ (`ASM-004`). Not child-directed under COPPA (not primarily under 13, no ads/accounts/purchases/social), but child-protective defaults still apply.
- **Expected descriptors:** ESRB E10+ — mild themes (grief, loss, loneliness, memory; gentle and hopeful); no violence, blood, language, sexual content, gambling, online interactivity, in-game purchases, ads or UGC. PEGI 7 — mild themes; no scary/horror content. IARC questionnaire answers: mild themes; no ads/IAP; no user-generated content; no online communication; optional anonymous analytics Off by default.
- **Submissions pending (`OQ-007`):** ESRB/PEGI/IARC questionnaires have **not** been submitted; final descriptors come from the official rating body. If any submitter adds content that changes answers (for example new characters or scary imagery), re-rate.
- **Children's protections:** no ads, purchases, external links, social features, accounts, chat, gifts or loot boxes; analytics Off by default, anonymous, no behavioural targeting; no manipulation/guilt copy; parent/guardian not required to play because no data is collected by default.

### 5.2 Privacy policy and data inventory

| Data item | Purpose | Required? | Legal basis (where GDPR applies) | Collected from | Shared with | Retention | Deletion method | Consent category | Child rule |
|---|---|---|---|---|---|---|---|---|---|
| `install_id` (random UUID) | Distinguish installs for aggregate funnels/return rate without personal data | Optional — only if analytics On | Consent (GDPR Art. 6(1)(a)) | Generated on device, not from hardware/account | Analytics endpoint (if approved; no vendor named) | Up to 13 months (`ASM`) | Reset in Settings → Data & Privacy (immediate); uninstall local | Analytics | Same Off default; no advertising ID |
| `session_id` (random ephemeral) | Deduplicate events within a run | Optional — analytics On | Consent | Generated in memory | Analytics endpoint | Discarded at exit; queued with events ≤30 days | Cleared on withdrawal/uninstall | Analytics | Same |
| Anonymous gameplay events (`ANL-001`–`024` categorical params) | Fix confusing requests/tutorial/accessibility, technical health | Optional — analytics On | Consent | Player actions in game | Analytics endpoint | 13 months (`ASM`) | Withdrawal clears unsent queue; endpoint deletion request via support | Analytics | Same; no free text, no PII |
| Local saves `slot1..3.json` | Continue progress | Required for play (stays on device) | Performance of contract / legitimate use | Gameplay | Not shared by game (platform backup only if player enables) | Until player deletes slot/uninstalls | Delete slot in game or delete local files/uninstall | None (local only) | Local only |
| Local settings `settings.json` (includes consent, install_id) | Remember preferences/consent | Required for preferences | Consent for analytics fields; local for others | Device/player settings | Not shared except analytics fields above | Until reset/uninstall | Delete/uninstall | Analytics for analytics fields | Same |
| Local diagnostic logs (sanitized category/code, no PII) | Recovery and QA | Local only | Legitimate interest in stability / local | Game runtime | Not transmitted unless consent On (only `error_logged` enum) | Rotate ≤5 files / 30 days local | Uninstall / log clear | Analytics for transmission | Same |
| Platform crash data (if platform collects it) | Crash triage | Optional platform-level, governed by platform settings | Platform consent/Policy | OS/platform crash reporter | Platform operator | Per platform policy (verify `POL`) | Platform settings / support | Platform | Verify platform family policy; no game PII beyond crash minidump |

**Privacy policy outline (to publish before store page):** who we are/contact; what is collected (above); what is **not** collected (name, email, account, location, contacts, microphone, camera, photos, advertising ID, free text); why; legal basis (consent for optional analytics); retention; sharing (only the analytics endpoint if approved; no sale/share); rights (access, erasure, rectification, objection/withdrawal, portability where applicable); how to withdraw/reset in Settings; children's privacy (no data collection from children unless parent consents; analytics off by default and anonymous; no ads); cookies/local storage (none in-game; platform client may use its own — verify); international transfers (verify endpoint region); changes; third-party list; contact/support; complaint right to supervisory authority. Regional requirements (GDPR, UK GDPR, CCPA/CPRA, COPPA, other US state laws, platform data-safety forms) require legal review before launch (`OQ-007`).

**Consent flow summary:** first-run `SCR-POPUP-05` before any analytics; toggle Off; **Continue Without Sharing** is primary/default; reject blocks nothing; consent saved locally; reopening from Settings shows current state; withdrawal stops transmission and clears unsent queue; no consent wall, no pre-ticked box, no repeated nagging (first-run once, then Settings only; if app closed before choice, prompt shows next launch).

### 5.3 Ad and IAP disclosures

- **No ads of any kind** (no interstitial, rewarded, banner, native, sponsorship). **No in-app purchases, DLC, subscriptions, loot boxes, gacha, season passes or purchases of hints.** Store copy and privacy page state this plainly. No parent gate or age gate is needed for purchases/external links because none exist; no external links are embedded in-game (Credits/Credits has no clickable link).
- **Refunds/support:** governed by the platform's refund policy (`POL-001`/`POL-004`, verify current); support contact/FAQ to be published before launch (`OQ-008`). No customer payment data ever touches the game (there are no purchases).
- **Revenue claims:** none; `profile.md` and store copy never promise retention, revenue or addiction.

### 5.4 Licence register

| Asset / Package ID | Name | Author / source | Type | Licence | Commercial use? | Attribution? | Modification? | Proof / link | Verification date |
|---|---|---|---|---|---|---|---|---|---|
| `PKG-UNITY-01` | Unity 6.3 LTS Editor + runtime | Unity Technologies | Engine/tool | Unity Companion License / Unity Terms (verify edition and revenue thresholds) | Yes per licence | Per Unity terms | Per licence | https://unity.com/legal (verify current) | 2026-12-30 recorded; verify at project start |
| `PKG-UNITY-02` | Input System, TextMeshPro, Localization, Addressables, Test Framework | Unity Technologies | Packages | Unity Companion License | Yes | No | Per licence | Unity package docs/`Packages/manifest.json` | 2026-12-30 recorded; verify package lock |
| `AST-FONT-001` | Fraunces (variable) | Undercase Type / Google Fonts | Font | SIL Open Font License 1.1 | Yes | OFL requires copyright/licence notice retention, not UI credit | Yes under OFL terms | https://fonts.google.com/specimen/Fraunces (verify at download) | 2026-12-30 recorded; **download proof HOLD** |
| `AST-FONT-002` | Nunito Sans (variable) | Vernon Adams / Google Fonts | Font | SIL Open Font License 1.1 | Yes | Same as OFL | Yes under OFL terms | https://fonts.google.com/specimen/Nunito+Sans (verify at download) | 2026-12-30 recorded; **download proof HOLD** |
| `GEN-ART-001` | All `AST-ENV-*`, `AST-CH-*`, `AST-ING-*`, `AST-OBJ-*`, `AST-VFX-*`, `AST-UI-*`, `AST-STORE-*`, `ANM-*` sheets | Project; generated candidates via external generative tools (tool/provider/version to be recorded per asset) | Art | Owned by project, subject to tool terms and review; AI-content disclosure per platform policy | Verify tool terms before use | No third-party attribution expected after review | Editing permitted if tool terms allow | `asset-engine.md`; provenance log to be completed | **HOLD** — no candidates produced/reviewed yet |
| `GEN-AUD-001` | All `SFX-*` variants and `MUS-*` tracks/stems | Project; generated or commissioned original audio (source to be recorded per file) | Audio | Owned by project or commissioned work-for-hire; no third-party samples unless licensed | Verify per source | No | Permitted per licence | `asset-engine.md` §3–4; provenance log to be completed | **HOLD** — audio not produced yet |
| `TOOL-PY-01` | Python 3.11+ standard library validators | Python Software Foundation | Tooling | PSF License 2.0 | Yes | No | Not distributed in game | https://docs.python.org/3/license.html | 2026-12-30 recorded |
| `ORG-PIPE-01` | WaterWheelSite `unity-publishing-pipeline` | WaterWheelSite (internal) | Build tooling | Internal project licence | Yes, internal | No | Per repo | https://github.com/WaterWheelSite/unity-publishing-pipeline | 2026-12-30 |
| `ORG-SKILL-01` | Gameplay Skill v3 references/templates | Local user skill package | Process reference | User-owned | Yes, internal process | No | Per user | Local `C:/Users/user/.claude/skills/gameplay` | 2026-12-30 |

No third-party runtime SDK (analytics, ads, IAP, notifications) is included in this plan. If any is added later, record its version, licence, data practices and a `POL` row before build. For AI-generated assets, record tool/provider/version, prompts, human reviewer, modifications and the platform's required disclosure (`POL-003`, verify current).

### 5.5 IP clearance

- **Names/trademark:** working title "Potion Merchant — The Apothecary of Impossible Things"; **formal trademark and store-similarity search is pending (`OQ-001`)**. Do not pay for or publish store page until a clearance search is reviewed; be prepared to rename the title while keeping the slug/package ID internal. The word "potion" and merchant-shop genre are common; differentiation is the Resonance Crafting system, story-first structure, no-economy design and cast/world names.
- **Similarity check (preliminary, qualitative):** no copied mechanics text, art, characters, names, UI layouts, music or code were used from any existing game; this package is original writing and data. A formal similarity check across store listings and trademarks is still required before launch (`OQ-001`). The generic premise "potion shop" is not claimed as exclusive; the specific expression (Milo, Brindle, Orrin, The Between, The Wayward Bottle, Resonance Crafting, experience-fragment ingredients) is original to this project.
- **Ownership:** commissioned art/audio contracts must assign work-for-hire/exploitation rights to the project owner; generated assets require tool terms review; contributors sign IP assignment; font/package licences retained in project records; no external links or unlicensed assets.
- **Notice/takedown:** if a similarity or licence complaint arrives, remove/flag the asset or request via store tools, document in incident log, replace, and re-verify before relaunch.

### 5.6 Terms, support and incident handling

- **Terms/EULA:** lightweight terms/notice published with the store page (licence to use, no warranty to extent permitted, privacy link, support contact, refunds per platform policy); no clause conflicts with platform terms; legal review before publication.
- **Support:** support email/FAQ URL published before store page (`OQ-008`); response target within **3 business days** (`ASM`); FAQ covers save location, backup recovery, sound/display settings, controller setup, accessibility options, known issues, how to report a bug without personal data. Review responses weekly during the first 90 days; never argue, never promise unreleased features.
- **Incident process:** detect (QA, reviews, support, opt-in error telemetry) → classify severity → disable affected feature/request/analytics via kill switch where possible → fix in hotfix → notify owner and (if privacy/legal) reviewer → publish accurate patch notes → document in Decision Log/incident log → re-run affected tests and ethics/a11y checks. Privacy incident: stop transmission, delete affected queued data, notify legal reviewer, follow applicable breach-notification law; no public guessing.
- **Security note:** no secrets in client (no server keys exist), no PII in logs, no unnecessary OS permissions; local saves contain no credentials; if an analytics endpoint is added, use HTTPS, minimise payload, no auth tokens in URLs, rate-limit queue.

## 6. 90-day post-launch plan

| Window | Focus | Actions | Rollback / kill switch | Review cadence |
|---|---|---|---|---|
| Weeks 1–2 | Stabilise | Monitor crash-free sessions, reviews, support tickets, opt-in analytics; hotfix P0/P1 only; patch notes; verify Steam Deck reports | Roll back to previous Steam depot build if hotfix regresses; disable request/feature flags | Daily first week, then every 2 days |
| Weeks 3–4 | Tune from evidence | Review tutorial/request funnels, fizzle flags, skip rates, 3-Drop rates, Thank You Test comments; adjust hint copy, tutorial prompt, distractor sets, audio balance — never add pressure, ads or grind | Each change behind a build flag/config; revert if warning KPI worsens | Weekly |
| Weeks 5–8 | Optional first free content drop ("Echo Tale 1") only if production capacity and quality bar exist | Add one or two optional Echo Requests with new vignette/lines (reuse existing ingredients/mechanics), validate content/prompts/tests, free for all owners | Feature-flag `echo_tale_1` and future `LVL-EX-*` IDs assigned when authored; disable with no save loss; rollback depot | Weekly |
| Weeks 9–12 | Second optional free update + satisfaction review | Second Echo Tale or polish/accessibility improvements from feedback; 90-day review of crash-free, Thank You Test, fairness, review sentiment, request funnel; publish retrospective to Decision Log | Same flags; Steam depot rollback; save-schema migration only with forward/back notes | Bi-weekly |

No seasonal events, limited-time offers, fake urgency, paid-only progress, daily streaks or notification pressure are planned. Any post-launch content stays free and optional if the game is premium with no DLC; any future paid expansion would require a new scope/decision and ethics review. All post-launch content must pass the same content validator, ethics audit, accessibility and smoke tests before release.

## 7. Acceptance criteria

- [x] Every platform policy item has a `POL` entry with source URL, date recorded, conservative value, owner and next review; `POL-001`–`POL-011` present; live re-check is explicitly pending.
- [x] Store assets, copy, preview video storyboard and screenshot plan are specified per target platform/planning; real captures pending at beta.
- [x] Closed Playtest (soft-launch substitute) plan has a 2–4 week window, metrics and go/no-go decision gates (`ASM`).
- [x] MVP scope, cut list, RACI, milestones, budget assumptions and 16-row risk register summary exist.
- [x] Age rating, privacy policy outline, data inventory, consent, children's rules and no-ads/no-IAP disclosures are specified.
- [x] Every third-party asset/package to date is in the licence register; generated/commissioned entries are marked HOLD for provenance.
- [ ] Trademark/similarity check complete — **HOLD** (`OQ-001`; formal search pending, store page blocked until cleared).
- [x] 90-day post-launch plan has rollback/kill switches and review cadence.
- [ ] Legal/privacy sign-off owner and date recorded — **HOLD** (`OQ-007`; roles listed, named reviewer/sign-off date pending).
- [x] No store copy violates ethics rule 15 (no guaranteed retention, revenue or addiction claims).

**Compliance note:** Potion Merchant is a premium, offline, single-player game with no ads, purchases, subscriptions, loot boxes, seasonal pressure, accounts or data sales. Optional analytics are off by default and anonymous. Legal, policy, age-rating and trademark items are clearly marked pending and must be completed before launch; nothing in this package is legal advice or a release sign-off.
