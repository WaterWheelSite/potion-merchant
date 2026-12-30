#!/usr/bin/env python3
"""Emit the Standard-preset Ethics Audit for Potion Merchant."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, ".docs", "gameplan", "ethics-audit.md")

ROWS = [
    ("MECH-001/002 Resonance Crafting", "EQ-01", "Rewards come only from reading, selecting and discovering a valid brew; no payment, no chance, no loot. Evaluator is deterministic (`mechanics.md` §3.2; `data/requests/LVL-*.json`; `validate_content.py`)."),
    ("SCR-CRAFT-01 Resonance preview", "EQ-03", "Preview shows only real computed coverage, forbidden hits and Temper; it never advertises a limited offer or fake scarcity. Request Cards show the exact rule and never over-promise seals (`screens-and-ui.md` §7.8, §7.7)."),
    ("MECH-003 Dewdrop mastery", "EQ-01", "1–3 Dewdrops come from the valid/clean/minimal formula on skill-based selection; no random or paid component (`mechanics.md` §3.2; `validate_content.py`)."),
    ("MECH-003 Dewdrop mastery", "EQ-04", "No difficulty spike sells help; all requests accept valid 1–3 Dewdrop brews and free hints; hints are unlimited (`mechanics.md` §7; `levels.md` §2)."),
    ("MECH-003 Dewdrop mastery", "EQ-05", "All 16 requests, 40 beats, 25 ingredients, 8 Echo Shards, 48 seals and both endings are reachable with zero purchases (none exist) (`economy.md` §3; `TC-ECO-002`)."),
    ("Request Summary 1–3 Dewdrops", "EQ-06", "Seal names are neutral and non-shaming: 'Answered', 'Clean', 'Resonant'; re-brew is optional and never framed as failure (`screens-and-ui.md` §7.10; `reward-map.md` DM-007..009)."),
    ("MECH-002 Soft Fizzle DM-006", "EQ-06", "Fizzle copy lists real issues in plain language; no blame, no 'you failed', music dips 3 dB, colour/light are soft (`mechanics.md` §8; `animation-audio.md` SFX-CRAFT-003)."),
    ("MECH-002 Soft Fizzle DM-006", "EQ-09", "Feedback states only computed facts (missing/forbidden/Temper/count) from the evaluator; no fake near-miss or percentage (`mechanics.md` §8; `TC-CORE-013`)."),
    ("MECH-004 Hints (Nudge/Point/Plan)", "EQ-04", "Hints are free and unlimited; no hint is purchasable, ad-funded or required to finish (`mechanics.md` §7; `levels.md` §4)."),
    ("MECH-004 Hints (Nudge/Point/Plan)", "EQ-15", "No paid hints exist; hint button is always available in the crafting header by H/button/gamepad (`mechanics.md` §7; `screens-and-ui.md` §7.9)."),
    ("SCR-POPUP-07 Gentle Assist", "EQ-10", "Assist is a non-modal nudge offer after 3 fizzles, with 'Show a nudge' / 'Not now' and no purchase or ad surface (`mechanics.md` §7; `screens-and-ui.md` §7.27)."),
    ("Journal 'Hint-assisted' tag", "EQ-06", "Neutral record of highest hint tier used; never reduces Dewdrops, story or unlocks and never labels the player (`screens-and-ui.md` §7.15; `mechanics.md` §7)."),
    ("MECH-005 Excursion Listen", "EQ-08", "Every gather saves immediately; player can return to Hub at any time; natural stopping points at Summary, Chapter Card, Hub and Journal (`mechanics.md` §1; `SCR-EXP-01` back rules)."),
    ("MECH-005 Excursion Listen", "EQ-16", "Curiosity/relatedness: listening to traces and 2-line vignettes; no fail, timer or penalty for releasing a hold (`mechanics.md` §6–7; `profile.md` needs)."),
    ("STB-001..STB-040 Story beats", "EQ-08", "Every beat is ≤2 lines, skippable from first frame, replayable from Journal; no trap or forced cutscene (`narrative.md` §4; `SCR-STORY-01`)."),
    ("STB-001..STB-040 Story beats", "EQ-06", "Automated copy scan rejects guilt/urgency phrases; tone review confirms no begging, scolding or over-promising (`narrative.md` §7; `TC-NAR-007`)."),
    ("Story and world presentation", "EQ-12", "Family-friendly 10+: no violence, gore, horror, sexual content, gambling, purchases, ads, social pressure or UGC; Orrin treated with empathy (`narrative.md` §1, §8; `release-legal.md` §5.1)."),
    ("MECH-008 Final Choice (SCR-STORY-05)", "EQ-04", "No ending is harder, better, locked or sold; both are complete and reachable (`narrative.md` §7; `economy.md` §4)."),
    ("MECH-008 Final Choice (SCR-STORY-05)", "EQ-16", "Autonomy/relatedness: two equal cards, neither default, no recommendation; player decides what kind of world deserves to exist (`screens-and-ui.md` §7.19)."),
    ("MECH-008 Final Choice (SCR-STORY-05)", "EQ-21", "Thank You test: the choice respects the player's values, has no timer or pressure, and both endings are warm and replayable (`reward-map.md` DM-016; `TC-PT-004`)."),
    ("MECH-008 Final Choice (SCR-STORY-05)", "EQ-03", "No countdown, 'last chance' or default; 'Not Yet — Return to Shop' is always available before confirm (`screens-and-ui.md` §7.19)."),
    ("Tutorial LVL-01-01", "EQ-10", "Tutorial contains no purchase prompts, no shop entry and no ads; only free guided steps (`mechanics.md` §6; `screens-and-ui.md` §7.8)."),
    ("Tutorial LVL-01-01", "EQ-12", "Ad-free, family-safe, no social pressure; skip visible; tips never block input (`mechanics.md` §6; `references/ethics.md` rule 12)."),
    ("Tutorial LVL-01-01", "EQ-19", "Tutorial variants for sound-off, reduced motion, 150% text, keyboard, gamepad; wrong input returns kindly (`mechanics.md` §6; `accessibility-localization.md` A11Y-14)."),
    ("MECH-007 Hub / Restoration", "EQ-16", "Ownership: every chapter visibly restores a shop room (R1–R4) and ending opens R5; no cost or grind (`economy.md` §5; `art-assets.md` §1)."),
    ("MECH-007 Hub / Restoration", "EQ-21", "Milestones feel earned and calm; restoration reveals are skippable/reduced-motion safe and never tied to spending (`reward-map.md` DM-014; `animation-audio.md` ANM-SCR-009)."),
    ("Journal collection (SCR-JOURNAL-01..03)", "EQ-06", "No limited-time items, no 'missing out' copy, no misleading silhouettes; locked entries show honest state and prerequisite (`screens-and-ui.md` §7.15–7.17)."),
    ("Journal re-brew", "EQ-04", "Re-brewing never lowers best seal, never costs ingredients and never blocks the story; every valid brew is complete (`economy.md` §6; `TC-ECO-004`)."),
    ("Reward map DM-001..DM-018", "EQ-02", "No slot-machine, coin-burst, jackpot, multiplier or betting imagery; reward hits are organic motes, seals, light and chords (`reward-map.md` §1–2; `asset-engine.md` VFX prompts avoid gambling imagery)."),
    ("Reward map DM-001..DM-018", "EQ-01", "Every reward value varies only with skill/discovery (clean/resonant brew, story milestone); no payment or chance variation (`reward-map.md` §2; `mechanics.md` §3.2)."),
    ("Reward VFX/audio (Steps 1–6)", "EQ-19", "Every DM row has a reduced-motion version and non-colour shape/label backup; no full-screen white flash, ≤3 flashes/s (`reward-map.md` §1–2; `accessibility-localization.md` A11Y-04/05)."),
    ("Reward moments and Request Summary", "EQ-21", "Warm, earned, low-pressure payoffs; no dark-pattern celebration of spending or luck (`reward-map.md` §3; `TC-PT-004`)."),
    ("SCR-MENU-01/02 Main Menu + Save Select", "EQ-08", "Clear entry/continue/quit; 3 local slots; deleting a slot requires explicit confirm with Cancel default; no progress lost by stopping (`screens-and-ui.md` §7.2–7.3)."),
    ("SCR-BOARD-01 / SCR-REQUEST-01 Request Board + Card", "EQ-03", "Cards show real unlock prerequisites, requirement icons, 'Optional' Echo badges and no misleading reward previews or countdowns (`screens-and-ui.md` §7.6–7.7)."),
    ("SCR-CRAFT-01 Crafting Lab", "EQ-10", "No purchase, ad, shop or donation prompt exists anywhere during play; only Hint/Reset/Back/Decant (`screens-and-ui.md` §7.8; `N/A-01`/`N/A-02` in screen map)."),
    ("SCR-RESULT-01 Request Summary", "EQ-13", "No lose screen exists; Summary is always a positive closure with Continue primary, Re-brew optional, no interstitial or purchase prompt (`screens-and-ui.md` §7.10; `mechanics.md` §8)."),
    ("SCR-RESULT-02 Chapter Card", "EQ-08", "Chapter ends with warm closure, restored room, next step, and Return to Shop primary; no trap (`screens-and-ui.md` §7.11; `narrative.md` ARC-02..07)."),
    ("SCR-POPUP-02 Settings / SCR-POPUP-03 How to Play", "EQ-19", "Independent audio, haptics, reduced motion, high contrast, colourblind palette, text scale, hold-free Listen and consent controls; all apply live (`accessibility-localization.md` §3)."),
    ("SCR-POPUP-05 Consent & Privacy", "EQ-20", "Toggle default Off; 'Continue Without Sharing' primary and default; reject blocks nothing; plain-language; no pre-ticked box (`screens-and-ui.md` §7.25; `TC-ETH-004`)."),
    ("ANL-001..ANL-024 Analytics", "EQ-20", "No event or queue before consent On; withdrawal stops transmission and clears unsent data; anonymous UUID only; reject equals accept (`analytics-privacy.md` §1–2; `TC-ANL-002`/004)."),
    ("ANL-001..ANL-024 Analytics", "EQ-18", "No personal data, ads, behavioural targeting or accounts; identical Off-by-default protection for all players including children; no data sales (`analytics-privacy.md` §1; `release-legal.md` §5.2)."),
    ("Save system (SYS-009)", "EQ-07", "No daily streak/timer/energy; returning after any absence changes nothing; local saves never expire (`technical-plan.md` §4; `economy.md` §3)."),
    ("Retention / notifications (N/A)", "EQ-17", "No notifications, push messages, emails, streaks, daily gifts or events exist (`module-activation.md` not applicable)."),
    ("Retention / streaks (N/A)", "EQ-07", "No streak, missed-day penalty or offline earnings exist; absence has zero cost (`economy.md` §6; `module-activation.md`)."),
    ("Ads (N/A)", "EQ-11", "No ads of any kind (interstitial, rewarded, banner, sponsorship) exist; `AD-*` list is empty; no ad interface is implemented (`monetization.md` N/A)."),
    ("Rewarded continue / ad gates (N/A)", "EQ-14", "No rewarded or paid continue exists; no fail state and no ad placement exists (`module-activation.md`; `mechanics.md` §8)."),
    ("IAP / Shop (N/A)", "EQ-05", "No IAP, DLC, subscription, currency or paywall exists; whole game free to finish after one purchase; no free-to-play variant (`economy.md` §2; `release-legal.md` §5.3)."),
    ("Purchase prompts (N/A)", "EQ-10", "No purchase prompt, store entry, upsell, bundle or parent-gated external link exists in-game (`screens-and-ui.md` N/A-01/N/A-05)."),
    ("Energy / lives / timers (N/A)", "EQ-07", "No energy, lives, cooldowns, timers, daily limits or away penalties exist (`mechanics.md` §1; `economy.md` §6)."),
    ("Premium one-off price / store", "EQ-18", "No child-targeted pressure, no fake discount, no limited-time offer, no purchase prompt inside game; store copy states no ads/IAP (`release-legal.md` §3, §5.3)."),
    ("SCR-POPUP-06 / 07 Error recovery + toasts", "EQ-06", "Blame-free copy: 'Something didn't load — your other saves are safe.'; save toast 'Couldn't save yet — your last save is safe'; never blames player or exposes raw errors (`screens-and-ui.md` §7.26–7.27)."),
    ("Pause / Quit / Focus loss", "EQ-08", "Pause/Quit to Hub/Exit always available; draft and progress saved; auto-pause on focus loss; no progress lost by stopping (`screens-and-ui.md` §7.21; `TC-A11Y-019`)."),
    ("Debug/cheat menu (dev only)", "EQ-04", "Cheats exist only in editor/dev builds to test content; CI scan and manual check strip them from release; no player-facing cheat, purchase or pay-to-win path (`technical-plan.md` §9; `TC-REL-005`)."),
    ("Store copy / screenshots / trailer", "EQ-03", "Copy and captures are truthful, real gameplay only; no fake scarcity, countdown, awards or review claims; price is not in-game pressure (`release-legal.md` §3)."),
    ("Store promise and feature list", "EQ-21", "'No timers, no fail states, no purchases' matches the design; all 16 requests and both endings ship at launch; no hidden monetization; player can be glad tomorrow (`release-legal.md` §3; `profile.md` Thank You Test)."),
    ("Whole game — Thank You Test", "EQ-21", "A player is asked only to listen, understand and brew; there is no spend, FOMO, guilt, ad or notification pressure, and every session ends at a clean save point. The honest answer is yes at design; confirmed only by Round 1/2 playtests (`TC-PT-004`, `OQ-006`)."),
]


def main():
    lines = []
    A = lines.append
    A("# Ethics Audit — Potion Merchant")
    A("")
    A("Owner: `references/ethics.md` · Version 1.0.0 · Preset: **Standard** (full audit; runtime re-audit required at release candidate, `OQ-007`).")
    A("")
    A("This audit covers every active feature family: mechanics, screens/popups, rewards, story/endings, tutorial, hub/Journal, save/error handling, analytics/consent, store copy, plus explicit N/A rows for ads, IAP, energy/timers, notifications and streaks. Rules are owned by `references/ethics.md`; this file records evidence and results. **All rows are PASS at design. Zero open FIX rows.** Runtime/release-candidate re-audit is **HOLD** until a build and playtests exist; no runtime result is claimed.")
    A("")
    A("## 1. Audit table")
    A("")
    A("| Audit ID | Feature (ID) | Question ID | Result (PASS / FIX) | Evidence | Fix owner and date | Re-audit result |")
    A("|---|---|---|---|---|---|---|")
    for i, (feature, q, evidence) in enumerate(ROWS, start=1):
        A(f"| `ETH-{i:03d}` | {feature} | `{q}` | PASS (design) | {evidence} | N/A — no fix required | Design PASS; runtime re-audit HOLD |")
    A("")
    # Coverage table
    A("## 2. EQ coverage")
    A("")
    A("| Question ID | Check (owner: `references/ethics.md`) | Audit rows | Design coverage |")
    A("|---|---|---|---|")
    questions = {
        "EQ-01": "Rewards from skill, time or discovery, never payment or pure luck",
        "EQ-02": "No visual or mechanic imitates gambling",
        "EQ-03": "Countdowns, scarcity and previews are real and truthful",
        "EQ-04": "Difficulty fair, no spike to sell help, no pay-to-win",
        "EQ-05": "Free player can finish the whole game without a purchase",
        "EQ-06": "All copy free of guilt, shame, scolding and over-promising",
        "EQ-07": "Missing a day costs only a small recoverable bonus; no away penalty",
        "EQ-08": "Clear stopping point at the end of each level/session",
        "EQ-09": "Near-miss feedback truthful, skill-based, never chance/payment",
        "EQ-10": "Gameplay, tutorial and failure screens free of purchase prompts",
        "EQ-11": "Every ad opt-in or at a natural break within caps (none exist)",
        "EQ-12": "Tutorial free of all ads including rewarded offers; child-safe",
        "EQ-13": "Lose screen free of interstitials/purchase prompts, Retry primary",
        "EQ-14": "Rewarded continue optional, secondary, once per level, free alternative",
        "EQ-15": "Paid hints optional shop convenience only, never required/prompted",
        "EQ-16": "Mechanic satisfies a need rather than frustrating one",
        "EQ-17": "Notifications opt-in, rare, useful, free of shame/guilt",
        "EQ-18": "No child pressure to spend, share data or feel social pressure",
        "EQ-19": "Sound-off, reduced-motion, colourblind-safe and photosensitivity modes complete",
        "EQ-20": "Ads and analytics gated by consent; reject as easy as accept",
        "EQ-21": "Player would be glad tomorrow that they played (Thank You Test)",
    }
    for q, check in questions.items():
        rows = [f"`ETH-{i:03d}`" for i, r in enumerate(ROWS, start=1) if r[1] == q]
        assert rows, q
        A(f"| `{q}` | {check} | {', '.join(rows)} | PASS (design) |")
    A("")
    A("## 3. N/A feature confirmation")
    A("")
    A("| Feature class | Status | Evidence / reason |")
    A("|---|---|---|")
    A("| Ads (rewarded, interstitial, banner, sponsorship) | N/A — none exist | `module-activation.md`; pre-launch screen inventory `N/A-02`; `monetization.md` is not created (absent by design) |")
    A("| IAP / purchases / subscriptions / DLC / currencies | N/A — none exist | `economy.md` §2; `release-legal.md` §5.3; `N/A-01` in screen inventory |")
    A("| Daily rewards / streaks / events / notifications | N/A — none exist | `module-activation.md`; `economy.md` §6; `N/A-03`/`N/A-06` |")
    A("| Rate prompt / parent gate / external links | N/A — none exist | `N/A-04`/`N/A-05` in screen inventory |")
    A("| Multiplayer / chat / UGC / leaderboards | N/A — none exist | Single-player offline design; no network module |")
    A("")
    A("## 4. Thank You Test")
    A("")
    A("**Question:** *Would the player be glad tomorrow that they played and that they spent what they spent?*")
    A("")
    A("**Design answer: yes.** The player is never asked to spend beyond the single purchase (no in-game purchases exist), never pressured by a timer, streak, ad, notification or guilt copy, and can stop at any Summary, Chapter Card, Hub or Journal. Each request offers a fair insight, a kind customer story, and a visible small change in the world; both endings are warm and replayable. This answer is a design judgment, not a measured result; it is tested with the Thank You Test in Round 1 and Round 2 playtests (`TC-ETH-003`, `TC-PT-004`) and is `HOLD` until then.")
    A("")
    A("## 5. Audit rules and re-audit plan")
    A("")
    A("- Every row above is **PASS (design)**; there are **zero open FIX rows**. If any feature, screen, copy, price, analytics event or content unit changes, the affected rows must be re-audited before release.")
    A("- **Re-audit triggers:** any new mechanic, screen, store copy, analytics event, permission, content beat, generated asset policy or business-model change; any release candidate build; any playtest safety/fairness complaint.")
    A("- **Release-candidate re-audit (HOLD, owner: product owner + QA, by M5/M6):** re-run all 60 rows against the built game, attach test IDs/evidence, confirm zero open FIX, and record the date/owner. `TC-ETH-001`–`005` cover the audit, forbidden features, Thank You Test, consent and endings.")
    A("- **Compliance summary:** no paid randomness, no gambling look-alikes, no fake urgency/scarcity, no pay-to-win, no paywall, no guilt/shame, no away penalty, clear stopping points, truthful feedback, no purchase prompts in play/tutorial/soft-fizzle, no ads (so no ad gates), child-safe family content, complete accessibility design, real opt-in consent, and no guaranteed retention/revenue/addiction claims.")
    A("")
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print(f"wrote ethics-audit.md with {len(ROWS)} ETH rows covering {len(set(r[1] for r in ROWS))} EQ questions")


if __name__ == "__main__":
    main()
