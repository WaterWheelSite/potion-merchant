# Screens and UI — Potion Merchant

Owner: `modules/ui-and-screens.md` · Version 1.0.0 · Visual depth rules: `art-assets.md`; animation/audio IDs: `animation-audio.md`; measurable accessibility rules: `accessibility-localization.md`.
Reference resolution **1920x1080**, landscape 16:9; CanvasScaler Scale With Screen Size, match 0.5; safe margin 48 px; base spacing unit 8 px.

## 1. Screen map and flow

```mermaid
flowchart TD
  BOOT[SCR-BOOT-01 Splash/Loading] --> CONSENT[SCR-POPUP-05 Consent & Privacy first run]
  CONSENT --> MENU[SCR-MENU-01 Main Menu]
  BOOT --> MENU
  MENU --> SAVES[SCR-MENU-02 Save Select]
  MENU --> SETTINGS[SCR-POPUP-02 Settings]
  MENU --> CREDITS[SCR-MENU-03 Credits]
  SAVES --> HUB[SCR-HUB-01 Shop Hub]
  HUB --> BOARD[SCR-BOARD-01 Request Board]
  HUB --> JOURNAL[SCR-JOURNAL-01/02/03 Journal]
  HUB --> MAP[SCR-MAP-01 Site Travel Map]
  HUB --> STORY[SCR-STORY-01 Story Beat Overlay]
  BOARD --> REQUEST[SCR-REQUEST-01 Request Card]
  REQUEST --> CRAFT[SCR-CRAFT-01 Crafting Lab]
  CRAFT --> HINT[SCR-CRAFT-02 Hint Panel]
  CRAFT --> SUMMARY[SCR-RESULT-01 Request Summary]
  SUMMARY --> CHAPTER[SCR-RESULT-02 Chapter Card & Restoration]
  CHAPTER --> HUB
  MAP --> EXP[SCR-EXP-01 Excursion Explore]
  EXP --> LISTEN[SCR-EXP-02 Listen & Vignette]
  LISTEN --> EXP
  EXP --> HUB
  SUMMARY --> FINALE[SCR-STORY-05 Final Choice LVL-04-03]
  FINALE --> ENDING[SCR-STORY-06 Ending & Epilogue]
  ENDING --> HUB
  HUB --> PAUSE[SCR-POPUP-01 Pause]
  PAUSE --> SETTINGS
  PAUSE --> HOWTO[SCR-POPUP-03 How to Play]
  JOURNAL --> STORY
```

**Every screen/popup/state inventory:**

| Screen ID | Name | Type | Notes |
|---|---|---|---|
| `SCR-BOOT-01` | Splash & Loading | Full screen | Boot/asset validation/loading |
| `SCR-MENU-01` | Main Menu | Full screen | Continue/New Game, Settings, Credits, Quit |
| `SCR-MENU-02` | Save Select | Full screen | 3 local slots, New Game/Continue/Delete |
| `SCR-MENU-03` | Credits | Full screen | Credits, licences, back; no external links |
| `SCR-HUB-01` | Shop Hub | Full screen (interactive) | Restorable 2.5D shop; hotspots |
| `SCR-BOARD-01` | Request Board | Full screen | Main + Echo cards, filters |
| `SCR-REQUEST-01` | Request Card Overlay | Full-screen overlay | Client, story intro, requirements |
| `SCR-CRAFT-01` | Crafting Lab | Full screen | Shelf, slots, Alembic, Resonance Ring |
| `SCR-CRAFT-02` | Hint Panel | Overlay/popup | Nudge / Point / Plan |
| `SCR-RESULT-01` | Request Summary | Full screen | Outcome vignette, Dewdrops, rewards |
| `SCR-RESULT-02` | Chapter Card & Restoration | Full-screen overlay | Chapter emblem, restored room, next step |
| `SCR-EXP-01` | Excursion Explore HUD | Full screen (interactive) | Walk, Memory Traces, Echo Shards |
| `SCR-EXP-02` | Listen & Vignette Overlay | Overlay | Hold progress + gather story |
| `SCR-MAP-01` | Site Travel Map | Full-screen overlay | Hub + 5 site nodes |
| `SCR-JOURNAL-01` | Journal — Requests | Full screen | 16 recipe pages, best seals, re-brew |
| `SCR-JOURNAL-02` | Journal — Ingredients | Full screen | 25 ingredient pages |
| `SCR-JOURNAL-03` | Journal — Story & Echoes | Full screen | 40 beats, 8 Echo Shards, endings replay |
| `SCR-STORY-01` | Story Beat Dialogue Overlay | Overlay | Two-line skippable beats |
| `SCR-STORY-05` | Final Choice | Full-screen overlay | Equal ending choice + confirm |
| `SCR-STORY-06` | Ending & Epilogue | Full screen | Ending illustration, epilogue, journal |
| `SCR-POPUP-01` | Pause | Popup | Resume, Settings, How to Play, Quit |
| `SCR-POPUP-02` | Settings | Popup (tabbed) | Audio, Display, Accessibility, Controls, Data & Privacy |
| `SCR-POPUP-03` | How to Play | Popup | 4 visual pages + replay tutorial |
| `SCR-POPUP-04` | Confirm Dialog | Popup | Destructive/ending confirmations |
| `SCR-POPUP-05` | Consent & Privacy | Popup | First-run opt-in analytics; reopen from Settings |
| `SCR-POPUP-06` | Error Recovery | Popup | Plain-language retry / backup / quit |
| `SCR-POPUP-07` | Toast Layer | Global overlay | Non-blocking messages and assist offer |
| `N/A-01` | Shop / Purchase / Restore | N/A | No purchases, IAP, currency or store integration exist (`ASM-003`) |
| `N/A-02` | Ad Offer / Interstitial / Banner | N/A | No ads of any kind exist (`ASM-003`, ethics rule 11) |
| `N/A-03` | Daily Reward / Daily Puzzle / Streak | N/A | No daily loop, timers, streaks or live ops exist |
| `N/A-04` | Rate Prompt | N/A | No in-game store-rating prompt; no external links in game |
| `N/A-05` | Parent Gate | N/A | No purchases, external links, accounts, UGC or data-sharing features; audience 10+ |
| `N/A-06` | Language / Notification Settings | N/A | English-only launch (`ASM-011`); no notifications exist |
| `N/A-07` | Leaderboard / Friends / Social | N/A | Single-player only; no network, UGC or social features |

### 1.1 Navigation, back and platform rules

- **Back stack:** `Back`/`Esc`/gamepad B closes the top popup/overlay first; if none, opens `SCR-POPUP-01` Pause in hub/craft/excursion or returns to parent (`Save Select → Main Menu`, `Request Card → Request Board`, `Board/Journal/Map → Hub`, `Credits/Settings → previous`). In `SCR-CRAFT-01` back never discards the selection: it saves the draft and returns to `SCR-REQUEST-01`.
- **Android back / web focus loss / browser resize:** N/A — no mobile or web launch target (`ASM-002`). Windows focus loss auto-pauses (0.2 s) and mutes audio; Steam Deck sleep/overlay triggers the same Pause path.
- **Home/quit confirmation:** quitting from hub/craft/excursion via Pause → Quit to Desktop has no unsaved progress because everything is auto-saved; the only confirmations are New Game over an existing slot, Delete Save, ending choice and Quit from Main Menu (optional; default Cancel). No confirmation is used to pressure the player.
- **Purchase / consent / parent gate paths:** purchase and parent gate do not exist. Consent is `SCR-POPUP-05` only, shown once before any analytics on first launch and reopened from Settings → Data & Privacy; rejecting is the default and blocks nothing.
- **Deep links:** none (no notifications or external links). `SCR-BOOT-01` always lands on `SCR-MENU-01` or first-run Consent.
- **Debounce:** all navigation buttons 300 ms; Decant 600 ms plus state lock; Ending Confirm 600 ms; reward/seal/claim idempotent by request ID.
- **Save-on-leave:** every screen transition saves when it changes progress; no screen can strand unsaved state.

## 2. Visual identity and 2.5D look

- **Five adjectives:** handcrafted, luminous, wistful, cozy, storybook.
- **Six reference images in words:** (1) a crooked glass apothecary glowing at dusk on a cobbled lane; (2) a sleeping crescent moon reflected in a brass telescope lens; (3) a copper alembic with violet-gold liquid and tiny suspended stars; (4) rain falling from a pocket-sized cloud onto rosemary in a copper planter; (5) a velvet theatre seat filled with warm dust and a single paper moon; (6) four small hand-blown bottles on a linen table, each holding a different coloured light.
- **Shape language:** rounded vessels, arches, soft asymmetrical silhouettes, bottle curves, scalloped labels, leaf and bell shapes; sharp geometry only for brambles and ink strokes; no harsh modern corners.
- **Line and light:** 4 px ink `#1E2433` outline with rounded joins; 2 px darker inner contour; fixed top-left 45-degree light; warm rim highlight on the upper-left edge; soft contact shadows under all props; no flat unshaded final UI.
- **World look:** layered 2D painted diorama with soft 3D-like depth (see `art-assets.md`); every location has far/mid/near/foreground layers and a Dormant and Restored state (sites) or base + restoration overlays (shop).
- **World visual progression:** Chapter 1 shop = dusty quiet counter + dormant garden; R1 Rain Garden; R2 Moon Loft Library; R3 Ember Hearth Laboratory; R4 Long Table & Map Room; R5 Between Window after an ending. Sites visibly shift from Dormant to Restored after their chapter potion/festival.
- **UI depth stack:** elevation E0 world; E1 panels/cards/Journal (bevel 8 px, shadow +4/+6 blur 10 30%); E2 popups/modals (bevel 12 px, shadow +6/+8 blur 16 35%); E3 toasts (bevel 8 px, shadow +8/+10 blur 20 40%). Every panel, card, button, icon medallion and popup uses this system; flat unshaded rectangles are not final art.

## 3. Colour tokens

| Token | Hex | Use | Contrast note |
|---|---|---|---|
| Primary | `#2F8F83` | Teal fills, selected underlines, panel inlays | Non-text fill; with cream text only at large size (3.58:1) |
| Primary-deep | `#246E65` | Primary button lower gradient stop, pressed body | Cream `#FFF4DC` text 5.50:1 |
| Secondary | `#6D4E8C` | Plum accents, Resonant seal halo, Story/Echo accents | Decorative; text uses Text Primary |
| Accent | `#E3A43B` | Amber highlights, Base-slot rim, reward accents | Non-text; warning text uses Warning |
| Background 1 | `#1E2433` | Ink background, modal scrim base, world night | Cream text 12.68:1 |
| Background 2 | `#F6E7C9` | Parchment surfaces, Journal pages | Text primary 12.26:1 |
| Background 2-deep | `#E8D3A8` | Recessed parchment, panel gradients | Secondary text uses `#555266` 5.14:1 |
| Surface | `#FFF4DC` | Raised cards, modal inner surface | Text primary 14.2:1 |
| Text primary | `#222638` | Body text on parchment/cream | 12.26:1 on parchment; 14.2:1 on surface |
| Text secondary | `#555266` | Captions, helper text on parchment/cream | 5.14:1 on deep parchment; 6.0:1 on parchment |
| Text on dark | `#F6E7C9` | Body text on ink | 12.68:1 |
| Text on dark secondary | `#CFC6DA` | Captions on ink | 9.40:1 |
| Success | `#2F6F5A` | "Valid" text/icons on parchment | 4.85:1 |
| Warning | `#7A4E0C` | "Check this" text/icons on parchment | 5.88:1 |
| Error | `#A53F3F` | Soft error text on parchment (never harsh red) | 5.08:1 |
| Disabled | `#777389` | Disabled text/icons on parchment | 3.74:1 — disabled controls exempt; paired with shape/state |
| Focus ring | `#1F78A8` on light / `#4FC3F7` on dark | 4 px two-tone ring (outer 1 px cream/ink hairline) | 3.99:1 on parchment; 7.73:1 on ink; 3.0:1 on primary-deep |
| Selected | `#2F8F83` + amber underline + 4 px lift | Selected tabs/cards/nodes | Never colour-only |
| Pressed | `#246E65` | Primary pressed; secondary darkens parchment to `#DCC596` | Bevel travel + shadow shrink also signal |
| Essence Rain | `#4F9FD8` + teardrop | Ingredient/Essence icons | Always paired with shape + label |
| Essence Dream | `#8B7BD8` + crescent | Ingredient/Essence icons | Always paired with shape + label |
| Essence Root | `#6F8E55` + spiral leaf | Ingredient/Essence icons | Always paired with shape + label |
| Essence Warmth | `#E08A3C` + rounded cup | Ingredient/Essence icons | Always paired with shape + label |
| Essence Mirth | `#E86A9A` + bell | Ingredient/Essence icons | Always paired with shape + label |
| Essence Spark | `#F2C84B` + four-point diamond | Ingredient/Essence icons | Always paired with shape + label |
| Essence Voice | `#2FA7A0` + three sound rings | Ingredient/Essence icons | Always paired with shape + label |
| Essence Hush | `#7C93A8` + closed eye/feather | Ingredient/Essence icons | Always paired with shape + label |
| Temper Cool | `#58A7C9` + six-point snowflake | Temper icons/preview | Always paired with shape + text |
| Temper Warm | `#E08A45` + steam lines in a circle | Temper icons/preview | Always paired with shape + text |
| Temper Bright | `#F2C84B` + eight-point sunburst | Temper icons/preview | Always paired with shape + text |
| Forbidden slash | `#A53F3F` + diagonal pattern + X notch | Forbidden Essence overlay | Never colour-only; text "Forbidden" |
| Reward steps 1–6 | `#2F8F83/#9EE6D5`, `#E3A43B/#FFD27A`, `#D97A86/#FFC2CB`, `#6D4E8C/#FFD27A`, `#F2C84B/#FFF2B8`, `#FFB45C/#FFF6D6` | Reward-hit VFX only | Owned by `references/game-feel-and-reward.md` and `reward-map.md`; shape backups and reduced-motion versions there |

**Colourblind-safe palette variant (Settings → Colourblind-safe palette):** keeps the same shapes/labels and shifts Essence hues for protanopia/deuteranopia separation: Rain `#2E7FD0`, Dream `#6A55CC`, Root `#7B8F2E`, Warmth `#D9731C`, Mirth `#C24E9B`, Spark `#E8D23A`, Voice `#1C9FB0`, Hush `#6B7FA6`; Temper Cool `#3E9BD6`, Warm `#D27A32`, Bright `#F0D044`. Tritanopia simulation additionally relies on the shape glyphs and text labels (snowflake/steam/sunburst; teardrop/crescent/spiral leaf/cup/bell/diamond/sound rings/closed eye). High Contrast mode flattens gloss, strengthens ink outlines to 6 px and uses pure cream `#FFF8EA` on ink `#151A26` for panels.

## 4. Typography

| Role | Font | Licence | Size / line at 1080p | Use |
|---|---|---|---|---|
| Title | Fraunces SemiBold 600 | SIL OFL 1.1 (`AST-FONT-001`, verify) | 64 / 72 px | Screen titles, chapter/ending titles |
| Heading | Fraunces SemiBold 600 | SIL OFL 1.1 | 40 / 48 px | Panel titles, chapter card |
| Subheading | Fraunces Medium 500 | SIL OFL 1.1 | 28 / 36 px | Card headers, section headers |
| Body | Nunito Sans Regular 400 | SIL OFL 1.1 (`AST-FONT-002`, verify) | 24 / 34 px | Dialogue, request text, descriptions |
| Caption | Nunito Sans Regular 400 | SIL OFL 1.1 | 18 / 26 px | Helper text, metadata, captions |
| Button | Nunito Sans SemiBold 600 | SIL OFL 1.1 | 26 / 32 px | Button labels |
| Number / score | Nunito Sans Bold 700 | SIL OFL 1.1 | 36 / 44 px | Dewdrop counts, counters, timers (none) |
| Fallback | Segoe UI / system sans for body; Georgia for display | System | — | Missing-glyph fallback only |

- **Minimum body size:** 24 px at 1080p (18 px captions); **text scaling** 100 / 125 / 150% multiplies Body/Caption/Button sizes and reflows panels (no clipping, no lost actions); headings cap at 120% to preserve layout. All strings are localization keys; no text baked into images except the approved `AST-UI-015-logo` wordmark.
- **Outline/shadow:** body text on busy art uses a 2 px ink shadow at 60% or sits on a parchment/ink panel; never rely on shadow for contrast.
- **Numbers and plurals:** Dewdrops shown as icons + numeral ("2 of 3"); Ice Shards as "3 of 8"; no currency or date formatting in gameplay; plural strings keyed with ICU plural rules.
- **Expansion:** 40% allowance in body/buttons; pseudo-localization at 140% must pass the layout matrix (`accessibility-localization.md`).

## 5. Layout and resolution

- **Reference:** 1920x1080; CanvasScaler Scale With Screen Size, reference 1920x1080, match 0.5; world camera orthographic size 5.4 at 16:9 with edge-safe framing.
- **Spacing scale:** 4, 8, 16, 24, 32, 48, 64 px. Panel padding 24 px; popup padding 32 px; button padding 24x16 px; hit areas at least 48x48 px (PC/Deck pointer + focus).
- **Aspect support:** 16:9, 16:10, 21:9; letterbox-free layout with side anchors and clamped world camera (parallax extends); 4:3 is not supported (show a non-blocking "best at 16:9 or wider" note in Settings).
- **Test matrix (6):** 1280x720 (min), 1366x768, 1920x1080, 1920x1200 / 1280x800 Steam Deck (16:10), 2560x1080 (21:9), 3440x1440 (21:9 ultrawide). Check every screen for overlap, clipping, focus order, 150% text and 140% pseudo-localization.
- **Safe area:** 48 px margin at 1080p (5% at ultrawide); HUD corners stay inside 48 px; nothing critical in the outer 32 px.

## 6. Components

| Component | Size (px at 1080p) | States | Depth tokens | Assets | ANM IDs | SFX IDs |
|---|---|---|---|---|---|---|
| Primary button | ≥360x88, 9-slice 32 px | default, hover, pressed, disabled, focused, loading (spinner) | E1, bevel 10 px, press travel 10 px, shadow +4/+6 blur 10 30% | `AST-UI-001-default/pressed/disabled/focused/hover` | `ANM-UI-001`–`004` | `SFX-UI-001` |
| Secondary button | ≥280x76, 9-slice 32 px | default, hover, pressed, disabled, focused | E1, bevel 8 px, travel 8 px | `AST-UI-002-*` | `ANM-UI-005` | `SFX-001` |
| Icon button | 72x72 visual, 48x48 min hit | default, pressed, disabled, focused | E1, bevel 8 px, travel 6 px | `AST-UI-003-*` + `AST-UI-014-*` | `ANM-UI-003`, `004`, `008` | `SFX-UI-001`, `002` |
| Toggle | 104x56 | on, off, focused, disabled | E1, bevel 6 px | `AST-UI-008-on/off/focused` | `ANM-UI-006` | `SFX-UI-011` |
| Slider | track 360x40, knob 56x56, hit 48 px | default, focused, disabled, dragging | E0/E1 | `AST-UI-019-track`, `-handle_default`, `-handle_focus`, fill `AST-UI-009` | `ANM-UI-017` | `SFX-UI-002` |
| Tab | ≥180x64 | default, selected, focused, disabled | E1, selected lifts 4 px | `AST-UI-004-*` | `ANM-UI-007` | `SFX-UI-014` |
| Card | 360x480 min (request card 640x896 at 2x) | default, hover, selected, locked, completed | E1, bevel 8 px | `AST-UI-006-default`, `AST-UI-010-*`, `AST-UI-020-*` | `ANM-UI-010`, `ANM-CRAFT-013` | `SFX-UI-005`, `007` |
| Popup | 1024x768 max, 9-slice 48 px | opening, open, closing | E2, bevel 12 px, shadow +6/+8 blur 16 35% | `AST-UI-007-default`, `AST-UI-006-elevated` | `ANM-UI-011` | `SFX-UI-006` |
| Toast | 720x88 | showing, hiding | E3, bevel 8 px, shadow +8/+10 blur 20 40% | `AST-UI-006-default` | `ANM-UI-016` | `SFX-UI-007` |
| Progress bar | 480x32 track, 9-slice fill | 0–100%, complete | E0 recessed | `AST-UI-006-default` backing, `AST-UI-009-fill` | `ANM-EXP-002` (hold), `ANM-CRAFT-004` (brew) | `SFX-EXP-002`, `SFX-CRAFT-004` |
| Dewdrop rating | 64x64 per seal | 0, 1, 2, 3 filled | E1 | `AST-UI-011-dew1/dew2/dew3` | `ANM-CRAFT-007`, `ANM-UI-019` | `SFX-RWD-007` |
| Status badge | 140x40 | info, valid, warning, forbidden, locked, new | E1 | `AST-UI-006-default` base + runtime icon | `ANM-UI-019` | `SFX-UI-012` |
| Tooltip | max 420 px wide | hidden, shown | E2 | `AST-UI-006-elevated` | `ANM-UI-016` | `SFX-UI-002` |
| List item | 720x72 | default, hover, selected, focused, disabled | E1 | `AST-UI-006-default` | `ANM-UI-007` | `SFX-UI-014` |
| Chart / map node | 96x96 medallion + 320x56 label | locked, available, current, completed, focused | E1 | `AST-UI-016-*`, `AST-UI-016-locked` | `ANM-MAP-001`–`006` | `SFX-UI-002`, `012` |
| Loading spinner | 64x64 | spinning, reduced-motion static | E0 | `AST-UI-015-logo` emblem static; procedural ring | N/A — reduced motion shows static "Loading…" text + progress bar | N/A |
| Scroll view | viewport with 24 px inset, 12 px scrollbar | idle, dragging, focused | E0 recessed | `AST-UI-006-default` | N/A — native scroll; no bounce | `SFX-UI-002` |
| Confirmation dialog | popup 760x480 | default, confirm-focused, cancel-focused | E2 | `AST-UI-007-default` | `ANM-UI-011` | `SFX-UI-006` |
| Consent toggle | toggle 104x56 + 720x120 row | off, on, focused | E1 | `AST-UI-008-*` | `ANM-UI-006` | `SFX-UI-011` |
| Request Card | 640x896 (2x) | locked, available, active, completed | E1 | `AST-UI-010-*`, `AST-UI-012-*`, `AST-UI-013-*`, `AST-UI-011-*` | `ANM-CRAFT-013`, `ANM-UI-019` | `SFX-UI-007` |
| Ingredient Shelf Card | 192x192 tile + 64 px label strip | default, selected, forbidden, in_brew, focused | E1, bevel 6 px | `AST-UI-020-*`, `AST-ING-###`, `AST-UI-012-*`, `AST-UI-013-*` | `ANM-CRAFT-001`, `002`, `008` | `SFX-CRAFT-001`, `002`, `006` |
| Resonance Ring | 440x440 | neutral, covered, missing, forbidden, extra, temper-match, temper-mismatch | E1 inset | `AST-OBJ-002-ring_base/active`, `AST-UI-012-*`, `AST-UI-013-*` | `ANM-CRAFT-003`, `011` | `SFX-CRAFT-011`, `013` |

**Every interactive component state animation:** default/ambient loop where it helps (`ANM-UI-001` on primary buttons only, subtle), hover (desktop, `ANM-UI-002`), focus ring (`ANM-UI-008`, always visible for keyboard/gamepad), press-down ≤80 ms (`ANM-UI-003`/`005`), release/spring-back 160–200 ms (`ANM-UI-004`/`005`), disabled (`ANM-UI-009`), error/soft shake (`ANM-UI-018`), success flash (`ANM-UI-019`). No button relies only on colour.

## 7. Screen specifications

Every screen below uses the layout conventions above; only screen-specific details are repeated. All interactive elements are reachable by keyboard, mouse and gamepad; focus order follows reading order and wraps inside modals; all buttons have 300 ms navigation debounce unless noted.

### 7.1 `SCR-BOOT-01` — Splash & Loading
| Field | Content |
|---|---|
| Purpose / REQ | Boot, validate saves/content, show splash, load to menu. REQ-012, REQ-016, REQ-017 |
| Preconditions | App launch |
| Layout / elements | Full-bleed `AST-UI-015-splash`; `AST-UI-015-logo` wordmark centred upper third; progress bar 480x32 at lower centre; version text caption lower-right; no cancel button |
| States | Loading (spinner/progress), ready, validation error → `SCR-POPUP-06`; reduced motion uses static splash + progress |
| Actions | None until loaded; any confirm after 300 ms may skip splash once loading is complete |
| Animations / sounds | `ANM-SCR-001`, `ANM-SCR-002`; no music until ready (then `MUS-001` fades in); `SFX-UI-005` on transition |
| Back behaviour | Disabled; cannot exit mid-load except OS close |
| Edge cases | Slow storage: progress never stalls silently after 5 s (`ASM`) → show "Still loading…" caption; missing save file → start fresh without error; missing asset group → `SCR-POPUP-06` |
| Accessibility | Progress has numeric percentage text and screen-reader announcement at 25/50/75/100%; logo has alt "Potion Merchant — The Apothecary of Impossible Things"; sound-off path has no critical sound |
| Analytics | `ANL-001` (app_open) only if analytics consent already granted; `ANL-002` (first_open) on first launch only, after consent if granted; nothing before consent |

### 7.2 `SCR-MENU-01` — Main Menu
| Field | Content |
|---|---|
| Purpose / REQ | Entry to play, settings, credits, quit. REQ-012 |
| Preconditions | Boot complete; first-run consent resolved |
| Layout / elements | `AST-UI-015-menu_bg` full-bleed; `AST-UI-015-logo` top-left; left-lower button column: **Continue** (largest, primary; "New Game" if no save), Save Slots (secondary), Settings (secondary), Credits (secondary), Quit (secondary); progress chip "Chapter n · x/12 requests · y/48 seals" if save exists; version caption |
| States | Has save / no save; hover, pressed, focused; offline (no effect, game is offline) |
| Actions | Continue → `SCR-HUB-01` (most recent slot) or `SCR-MENU-02` if none; Save Slots → `SCR-MENU-02`; Settings → `SCR-POPUP-02`; Credits → `SCR-MENU-03`; Quit → `SCR-POPUP-04` confirm then exit |
| Animations / sounds | `ANM-SCR-003` (continue/new), `ANM-UI-001`–`005`, `ANM-UI-007`; `MUS-001` loop; `SFX-UI-001`, `SFX-UI-006` |
| Back behaviour | Esc opens Quit confirm (Cancel default) ; no other back destination |
| Edge cases | Rapid taps debounced 300 ms; no save → Continue becomes New Game and opens Save Select; long chapter titles localize at 40% expansion; controller focus starts on Continue |
| Accessibility | Lower-half primary actions for phone-style reach not required on PC; still keep buttons in left-lower column; focus visible; text 150% moves buttons above bottom margin; all icons have text |
| Analytics | None on show; `ANL-022` on settings change; `ANL-021` not here |

### 7.3 `SCR-MENU-02` — Save Select
| Field | Content |
|---|---|
| Purpose / REQ | Choose, create or delete one of 3 local slots. REQ-012, REQ-017 |
| Preconditions | From Main Menu |
| Layout / elements | Title "Choose a Keeper's Ledger"; 3 slot cards 480x560 in a row (or stacked at 150% text); each shows slot number, chapter emblem (`AST-UI-021-*`), "Chapter n — title" or "Empty", requests x/12, Dewdrops y/48, Echoes z/4, playtime h:mm, last saved local date/time; buttons per slot: **Continue** / **New Game** / **Delete** (secondary, danger-free soft error colour + confirm); Back button |
| States | Empty, valid, corrupted/backup recovered (toast), newer-version save ("Made with a newer version — not loaded; update the game"), loading |
| Actions | Continue → load slot → `SCR-HUB-01`; New Game → confirm if slot occupied → prologue → `SCR-HUB-01`; Delete → `SCR-POPUP-04` confirm → slot empty; Back → `SCR-MENU-01` |
| Animations / sounds | `ANM-SCR-003`, `ANM-UI-010`, `ANM-UI-011`, `ANM-UI-018` for corrupt warning; `MUS-001` continues; `SFX-UI-001`, `SFX-UI-006`, `SFX-UI-009` |
| Back behaviour | Esc/Back → Main Menu; no delete on back |
| Edge cases | Double-click New Game debounced 300 ms and idempotent; corrupted slot shows "Recovered from backup" or "Unreadable"; unreadable slot is never auto-deleted; save write failure toast keeps old save |
| Accessibility | Each slot is one labelled group ("Slot 1, Chapter 2, six of twelve requests…"); focus order slot 1→3→Back; Delete requires explicit Confirm; no colour-only status (text + icon) |
| Analytics | No custom `save_slot_selected` event exists in the 24-event schema, and no event fires on slot load. `ANL-024` error_logged fires only if a slot fails to load and consent is On. |

### 7.4 `SCR-MENU-03` — Credits
| Field | Content |
|---|---|
| Purpose / REQ | Show credits, licences and thank-you; no external links. REQ-012, REQ-022 |
| Preconditions | From Main Menu or post-ending credits button |
| Layout / elements | Parchment panel 1400x900 with scrolling list: "Potion Merchant — The Apothecary of Impossible Things", design/engineering/art/audio/QA roles, fonts Fraunces & Nunito Sans (SIL OFL 1.1), generated-asset review credit, "No ads. No purchases. No gambling. Thank you for listening."; Back button pinned bottom |
| States | Scrolling, at-end, focused Back |
| Actions | Scroll (wheel/arrows/right stick), Back → previous screen |
| Animations / sounds | `ANM-UI-010`, `ANM-UI-016`? Use panel slide; `MUS-015` if opened post-ending, else `MUS-001` continues; `SFX-UI-009` |
| Back behaviour | Esc/Back → previous screen |
| Edge cases | Long credits scroll by input; no external link can be opened; no auto-scroll in reduced motion (static pages) |
| Accessibility | Headings read in order; text selectable not required; 150% text reflows into two columns; no flashing |
| Analytics | None |

### 7.5 `SCR-HUB-01` — Shop Hub
| Field | Content |
|---|---|
| Purpose / REQ | Home base; choose request board, travel, journal, cabinet, or story. REQ-010, REQ-012 |
| Preconditions | Save loaded or new game started |
| Layout / elements | Layered hub: `AST-ENV-SHOP-FAR/MID/NEAR/FG` + active restoration overlays `AST-ENV-SHOP-R1`–`R5`; Milo (idle/cheer/think) near counter; Brindle ambient; `AST-OBJ-006-cabinet_0..4` Keepsake Cabinet; hotspot buttons along bottom (Journal, Request Board, Travel Map, Keepsake Cabinet, Pause); on first entry only, prologue `STB-001` via `SCR-STORY-01`; next-step chip "Next: [request title]" |
| States | Base (new game), R1/R2/R3/R4/R5 overlays, festival extras if `LVL-EX-02` done, post-ending (R5), prologue pending, focused hotspot |
| Actions | Request Board → `SCR-BOARD-01`; Journal → `SCR-JOURNAL-01`; Travel Map → `SCR-MAP-01`; Keepsake Cabinet → cabinet close-up overlay with 0–4 Keepsakes (text + art); Pause → `SCR-POPUP-01`; clickable hotspots highlight on focus |
| Animations / sounds | `ANM-SCR-003`, `ANM-AMB-001`–`009`, `ANM-CH-001` (Milo idle), `ANM-CH-009` (Brindle idle), `ANM-CH-043` (Bram asleep after R3), `ANM-UI-014` cabinet; `MUS-002` + `MUS-003` layers; `SFX-UI-005` |
| Back behaviour | Esc/Start → `SCR-POPUP-01` Pause |
| Edge cases | Returning mid-story always lands here; rapid hotspot clicks debounced; missing restoration overlay falls back to base with no error; 21:9 shows wider sides without stretching |
| Accessibility | Every hotspot is a labelled button ("Open Request Board, 2 available"); scene art has alt text; cabinet count also shown as "Keepsakes 2 of 4"; reduced motion stops all ambient loops and particles; sound-off shows hotspot labels and next-step chip |
| Analytics | `ANL-021` (journal_opened) when Journal opened; `ANL-019` when a restoration overlay is first revealed; `ANL-017`/`018` for prologue beat if consent |

### 7.6 `SCR-BOARD-01` — Request Board
| Field | Content |
|---|---|
| Purpose / REQ | Browse main and Echo requests, see status, choose an unlocked request. REQ-007, REQ-008, REQ-011, REQ-012 |
| Preconditions | Hub |
| Layout / elements | Title "Impossible Requests"; filter tabs All / Main / Echoes (`AST-UI-004-*`); grid of Request Cards `AST-UI-010-*` (3 columns at 16:9, 2 at 150% text) with client portrait, title, Essence/Temper icon strip, Dewdrop seals, status badge; locked cards show "After: [request title]"; Echo cards carry an "Optional" badge; right detail/preview panel on focus with "Open Request" primary button; lock reason label; Back button |
| States | Empty (no requests unlocked — impossible after prologue), populated, locked card selected, completed card selected, filtered empty (e.g., no Echo unlocked yet shows "Echo Requests appear as the shop remembers more."), focused |
| Actions | Focus/click card → preview; Open Request → `SCR-REQUEST-01` (available) or `SCR-JOURNAL-01` detail (completed with Re-brew/View story); Begin re-brew → `SCR-CRAFT-01`; filter tabs; Back → `SCR-HUB-01` |
| Animations / sounds | `ANM-SCR-004`, `ANM-UI-007`, `ANM-CRAFT-013`, `ANM-UI-019`, `ANM-UI-020` on new unlock; `MUS-002`; `SFX-UI-005`, `SFX-UI-014`, `SFX-UI-012` on unlock |
| Back behaviour | Esc → Hub; filter state remembered for session |
| Edge cases | 16 cards scroll; locked selection cannot open; rapid Open/Re-brew debounced 300 ms; long titles wrap to 2 lines at 150% text; completed cards show best seal and "Hint-assisted" tag only if hints were used |
| Accessibility | Cards are labelled buttons with status and requirements in the accessible name; no colour-only status; keyboard arrows move card focus, Enter opens; 150% text reflows grid to 1 column with scroll |
| Analytics | None on show; `ANL-008` fires only when a request actually starts |

### 7.7 `SCR-REQUEST-01` — Request Card Overlay
| Field | Content |
|---|---|
| Purpose / REQ | Present the customer, exact request, requirements and story intro; begin brew. REQ-001, REQ-006, REQ-008, REQ-012 |
| Preconditions | Unlocked request selected from Board or Journal re-brew |
| Layout / elements | Parchment full-screen overlay (`AST-UI-015-menu_bg` dimmed 55%); large `AST-UI-010-*` card left; client sprite (`AST-CH-*` request pose) right; title, request text; requirement strip: required Essence icons + labels, Temper icon + label (or "Any Temper" for finale), forbidden Essence icons + "Forbidden" text, slot count ("2–3 ingredients", "3 ingredients", "4 Keepsakes"); buttons **Begin Brewing** (primary) and Back; "Hints are free" caption |
| States | Available, re-brew mode (shows best seal + "Re-brew to improve your seal; story already complete"), finale mode (Keepsake tray note), loading portrait fallback |
| Actions | Intro beat plays via `SCR-STORY-01` (skippable); Begin Brewing → `SCR-CRAFT-01` (fires `ANL-008`); Back → Board/Journal; any confirm advances beat first |
| Animations / sounds | `ANM-SCR-004` in, `ANM-CRAFT-013` card face, `ANM-UI-012` text, `SFX-UI-007`, request `MUS-*` fades in |
| Back behaviour | Esc closes beat if open, else returns to Board/Journal |
| Edge cases | Re-brew never resets story flags; finale card lists four Keepsakes and no generic shelf; text 150% scrolls card; long request text scrolls inside card without clipping buttons |
| Accessibility | Requirement strip is text-first ("Rain, Root; Cool; no forbidden notes; two to three ingredients"); the card reads as one ordered group; Skip visible from first frame; reduced motion shows text instantly |
| Analytics | `ANL-017` when intro beat shows; `ANL-018` if skipped; `ANL-008` on Begin Brewing (params: request_id, mode=first/rebrew/finale, attempt_session) |

### 7.8 `SCR-CRAFT-01` — Crafting Lab
| Field | Content |
|---|---|
| Purpose / REQ | Core Resonance Crafting: choose ingredients, preview Essences/Temper, Decant. REQ-001–REQ-005, REQ-008, REQ-012 |
| Preconditions | From Request Card or re-brew |
| Layout / elements | Top bar: request title, requirement chips, slot rule, Hint button (`AST-UI-003-default` + `AST-UI-014-hint`), Reset Selection button, Back button. Left: Ingredient Shelf grid of `AST-UI-020-*` cards for gathered ingredients (scrollable) with bottle `AST-ING-###`, name, Essence and Temper icons. Centre: Alembic `AST-OBJ-001-idle/brewing/success/fizzle`, slots `AST-UI-005-*` labelled Base / Heart / Finish / Crown (Finish shown when max slots ≥3; Crown only in finale), placed ingredient bottles, Resonance Ring `AST-OBJ-002-ring_base/active` with 8 Essence pips, 3 Temper medallions and numeric Temper counts. Right: selected ingredient detail (name, Essence, Temper, potency, story line) or request helper; large **Decant** primary button (disabled with <min bottles); hint tip strip. Bottom: caption/status bar (live validation text; error/assist toasts appear here) |
| States | Selecting (default), dragging/picked, drag-over-slot, brewing (1.6 s locked), fizzle (1.4 s then Adjust), finale (4 Keepsake bottles only), hint open, reduced motion, 150% text (shelf collapses to drawer, ring scales 0.8) |
| Actions | Pick/place/swap/remove/reset; hover/focus bottle to read; Hint → `SCR-CRAFT-02`; Decant → `SYS-06` → Summary (`SYS-07`) or Fizzle (`SYS-08`); Back → Request Card (draft saved); finale → ceremony → `SCR-STORY-05` |
| Animations / sounds | `ANM-CRAFT-001`–`014`, `ANM-UI-008`/`010`/`011`/`018`, `ANM-FX-001`–`007`; `MUS-009` + `MUS-010` valid-preview stem; `SFX-CRAFT-001`–`014`, `SFX-RWD-005`/`010`; `HAP-001`–`004` |
| Back behaviour | Esc opens `SCR-POPUP-01` Pause (not discard); Back button returns to Request Card with draft saved; no confirmation needed |
| Edge cases | Dropping outside slots returns bottle; 4th bottle in a normal request rejected with soft shake; duplicate bottle moves existing slot; Base removal promotes Heart; invalid Decant preserves selection; rapid Decant ignored by 600 ms lock + state guard; alt-tab during brew resolves directly to valid/fizzle summary; controller disconnect auto-pauses; controller glyphs swap automatically |
| Accessibility | Every bottle and slot is focusable with label "Bottle of First Rain, Rain Essence, Cool Temper, potency 2, not placed"; Resonance Ring announces "Needs Rain, Root. Temper Cool: Cool 2, Warm 0, Bright 0. No forbidden notes. Ready to Decant." via live region; no colour-only signals; keyboard path: Tab to shelf, arrows move, Enter picks, Tab to slot, Enter places, H to hint, Enter on Decant; reduced motion uses static states + numeric text; sound-off play fully works |
| Analytics | `ANL-009` on each placement (request_id, ingredient_id, slot, placed_count); `ANL-010` on fizzle (missing, forbidden, temper, count failing flags); `ANL-011` on valid Decant (dewdrops, clean, minimal, ingredient_count); `ANL-013` on hint open (tier, request_id, fizzle_count); `ANL-014` when assist offer shows; `ANL-012` when a first-time request completes |

### 7.9 `SCR-CRAFT-02` — Hint Panel
| Field | Content |
|---|---|
| Purpose / REQ | Free 3-tier hints with live status; never changes the brew. REQ-003, REQ-012 |
| Preconditions | Crafting Lab; H / Hint button |
| Layout / elements | Right-side panel 560 px wide over `SCR-CRAFT-01`: title "A Little Nudge"; three tier tabs Nudge / Point / Plan (`AST-UI-004-*`); content area with text; live status box (missing/forbidden/Temper/count or "Valid — Decant when ready"); "Point" shows `AST-ING-###` highlighted; Plan shows slot list with named ingredients and icons; buttons "Close" and (Point/Plan only) "Highlight in shelf"; note "Hints are free and never lower your Dewdrops." |
| States | Nudge, Point, Plan; no selection, invalid selection, valid selection; loading none |
| Actions | Switch tier; Highlight → puts a gentle amber outline on the pointed bottle (no auto-place); Close → returns to `SCR-CRAFT-01` with focus on Hint button |
| Animations / sounds | `ANM-CRAFT-010`, `ANM-UI-010`; `SFX-CRAFT-012`, `SFX-UI-014` |
| Back behaviour | Esc/Back closes hint panel first |
| Edge cases | Opening while fizzle is showing is allowed and keeps selection; hint tab switching debounced; current selection valid → Plan says "Your brew already works" rather than contradicting; no hint ever names a forbidden/hidden/unavailable ingredient |
| Accessibility | Panel is a modal-free region with focus moved to the active tab; text read in order; Point highlights also shown in text; no animation-dependent meaning; keyboard H toggles |
| Analytics | `ANL-013` each time the panel opens or a tier is newly opened (tier; request_id; current missing/forbidden/temper flags) |

### 7.10 `SCR-RESULT-01` — Request Summary
| Field | Content |
|---|---|
| Purpose / REQ | Reaction vignette, Dewdrops, reward text, next action; natural stopping point. REQ-001, REQ-006, REQ-012 |
| Preconditions | Valid Decant or post-ending return |
| Layout / elements | Top: 2.5D outcome vignette area using site/shop scene + customer/final pose; centre-bottom: `AST-UI-010-*` summary card with title, client, 1–3 Dewdrop seals (`AST-UI-011-*`) + numeric text "3 of 3 — Resonant", recipe line "Base: Bottle of First Rain · Heart: Hearthseed", reward text, "New Journal page" chip, "Hint-assisted" chip if applicable; buttons **Continue** (primary), **Re-brew for a higher seal** (secondary, hidden if 3 seals), **Open Journal** (secondary) |
| States | Vignette playing, settled, seals counting up, first completion vs re-brew (re-brew shows "Best seal kept: 3 of 3"), post-ending variant, reduced motion |
| Actions | Advance/skip vignette; Continue → Hub or Chapter Card (`SCR-RESULT-02`) if chapter just completed, or post-ending Hub; Re-brew → `SCR-CRAFT-01` (mastery mode); Open Journal → `SCR-JOURNAL-01` |
| Animations / sounds | `ANM-SCR-006`, `ANM-SCR-008`, `ANM-CRAFT-007`, `ANM-FX-002`–`005`; `SFX-RWD-003`/`004`/`005`/`007`/`006`; request `MUS-*` returns; `DM-007`–`013` |
| Back behaviour | Esc = Continue (never traps); if chapter card follows, opens it; re-brew is optional only via button |
| Edge cases | Rapid Continue debounced 300 ms; re-brew best seal = max(old,new); app close on Summary is safe (progress already saved); long reward text scrolls; no 0-Dewdrop state exists |
| Accessibility | Vignette has text equivalent of the outcome; Dewdrops announced as "3 of 3, Resonant"; count-up has final numeric value immediately in accessibility tree; reduced motion shows static frame + text; buttons have visible focus; sound-off shows all outcomes as text |
| Analytics | `ANL-012` request_complete fired once on first completion (request_id, dewdrops, hint_tier_max, fizzle_count, minutes_bucket); re-brew fires `ANL-011` on valid brew but not `ANL-012` twice |

### 7.11 `SCR-RESULT-02` — Chapter Card & Restoration
| Field | Content |
|---|---|
| Purpose / REQ | Celebrate chapter completion, reveal restored shop room, point to next chapter. REQ-010, REQ-012 |
| Preconditions | Third main request of a chapter completed and Summary closed; once per chapter (replayable via Journal? view only) |
| Layout / elements | Full-screen: left 55% restored shop room preview (base + new overlay `AST-ENV-SHOP-R1..R4`); right 45% chapter panel with emblem `AST-UI-021-chp0n`, "Chapter n complete", chapter title, 1–2 line reflection, "Restored: Rain Garden" with new room icon, next-chapter title and "Next: [request]" caption; button **Return to Shop** (primary); optional secondary "View Journal" |
| States | First reveal, reduced motion crossfade, replay view (no duplicate reward) |
| Actions | Return to Shop → `SCR-HUB-01` with new overlay; View Journal → `SCR-JOURNAL-01` |
| Animations / sounds | `ANM-SCR-009`, `ANM-FX-006`, `ANM-AMB-005`–`008`; quiet dip 200 ms → `SFX-RWD-009` + chapter theme swell; `MUS-003` layer rises when returning; `DM-014` |
| Back behaviour | Esc/Back = Return to Shop (no cancel needed) |
| Edge cases | App close before Return still keeps restoration/unlock (saved at Summary); long chapter title wraps 2 lines; no overlay if save was migrated from a state already complete (shows card once then marks seen) |
| Accessibility | Reflection text also names the room and next chapter; restoration announced via live region; reduced motion crossfade 400 ms + caption 2000 ms; sound-off has text caption "Room restored: Rain Garden" |
| Analytics | `ANL-019` shop_restored (chapter_id, restoration_id) once per chapter; `ANL-017` for chapter beat if shown |

### 7.12 `SCR-EXP-01` — Excursion Explore HUD
| Field | Content |
|---|---|
| Purpose / REQ | Walk a short 2.5D site, Listen at Memory Traces, optionally collect Echo Shards. REQ-004, REQ-005, REQ-012 |
| Preconditions | Site unlocked and traveled to from Map |
| Layout / elements | 4 parallax layer pairs (`AST-ENV-S0n-*-D/R`), Milo `AST-CH-001-idle/walk/listen`, Brindle `AST-CH-002-*`; Memory Traces `AST-OBJ-003-trace_dormant`; Echo Shards `AST-OBJ-004-shard_glint`; HUD: top-left site title + Dormant/Restored badge; top-right satchel chip "x/25" + Echo Shard chip "y/8"; bottom-centre context prompt "[E / A] Hold to Listen" when in radius; bottom-left Map button, bottom-right Journal + Pause buttons; no timer, no fail meter |
| States | Exploring, trace in radius, Listening (→ overlay), vignette, trace gathered, all traces gathered, reduced motion, 150% text, controller glyph mode |
| Actions | A/D/arrows/left stick walk; hold E/Space/left-click/gamepad A on trace → `SCR-EXP-02`; Interact Echo Shard; M/Map → `SCR-MAP-01`; Journal J → `SCR-JOURNAL-01`; Esc/Start → Pause; travel back to hub via Map |
| Animations / sounds | `ANM-EXP-001`–`008`, `ANM-AMB-010`–`041`, `ANM-CH-001`–`010`; site `MUS-004`/`005`/`006`/`007`/`008`; `SFX-EXP-001`–`009` |
| Back behaviour | Esc/Start → Pause; leaving via Map is always allowed; gathered ingredients and Echo Shards are saved immediately |
| Edge cases | Repeated hold on gathered trace does nothing (gather is idempotent); release early pauses, never punishes; leaving radius cancels; controller disconnect pauses; no fall or out-of-bounds; low frame rate uses kinematic clamp, never spawns inside geometry |
| Accessibility | Context prompt is large text + glyph; Trace has shape/ring marker and world-space icon; Listen does not require holding a button simultaneously with movement (stop, then hold); sound-off shows progress bar + "Listening…" text; reduced motion removes parallax, mist and mote loops; keyboard-only and gamepad-only supported; no audio-only cue |
| Analytics | `ANL-015` ingredient_gathered (ingredient_id, site_id, hold_ms_bucket) once per new gather; `ANL-016` echo_shard_collected (shard_id, site_id) once each |

### 7.13 `SCR-EXP-02` — Listen & Vignette Overlay
| Field | Content |
|---|---|
| Purpose / REQ | Show Listen progress and a 2-line gather vignette; add ingredient. REQ-004, REQ-006, REQ-012 |
| Preconditions | Holding Listen on a dormant trace |
| Layout / elements | Dimmed world (35% ink scrim); centre lens focus `AST-OBJ-005-lens_raised`; progress ring 160 px with numeric "68%" and label "Listening…"; on completion, a 2-line vignette panel with ingredient bottle `AST-ING-###`, ingredient name, Essence/Temper icons and story line, Skip button from first frame; "Gathered" confirmation caption |
| States | Focusing, progress paused (released, 4 s retain), complete vignette, skipped, already gathered (not entered) |
| Actions | Hold continues focus; release pauses; moving out cancels; on vignette: Space/Enter/A/click advances, Skip/S/gamepad X skips; exit returns to `SCR-EXP-01` |
| Animations / sounds | `ANM-EXP-002`, `ANM-EXP-003`, `ANM-FX-001`/`002`, `ANM-UI-013`; `SFX-EXP-002`, `SFX-EXP-003`, `SFX-UI-008`; `HAP-003` |
| Back behaviour | Esc/Skip closes vignette (ingredient already granted on completion); during focusing, Cancel returns to explore with progress reset |
| Edge cases | Completion and release in the same frame resolves as complete (completion wins); app background during focus cancels; app close during vignette keeps the ingredient (saved at completion); rapid Skip debounced |
| Accessibility | Progress shown as numeric percent + bar; vignette text read in order; Skip visible and focusable; reduced motion static lens + bar; holding not required after 1.2 s completion; no sound needed |
| Analytics | Covered by `ANL-015` on gather; `ANL-018` if the story line is skipped? Use `ANL-018` only for story beats STB, not gather lines; no extra event |

### 7.14 `SCR-MAP-01` — Site Travel Map
| Field | Content |
|---|---|
| Purpose / REQ | Travel to unlocked sites, return to hub, see chapter progress. REQ-007, REQ-012 |
| Preconditions | Hub or excursion |
| Layout / elements | Illustrated parchment map (uses `AST-UI-018-parchment`) with 6 node medallions: Wayward Bottle hub centre, `AST-UI-016-lanternquay`, `-silverdream`, `-dragonsrest`, `-gaiety`, `-archive`; locked nodes show `AST-UI-016-locked` + label "Locked — after [request]"; unlocked labels; selected node detail panel with name, Dormant/Restored status, ingredient count x/y, Echo Shard count, **Travel** primary button; Back button; route dotted line `ANM-MAP-005` |
| States | Hub selected, site selected, locked selected, travel in progress (fade), current location badge |
| Actions | Focus/click node → detail; Travel → `SCR-EXP-01` (sites) or `SCR-HUB-01` (hub) with `ANL` none; locked node → soft shake + toast requirement; Back → previous screen |
| Animations / sounds | `ANM-MAP-001`–`006`, `ANM-SCR-012`; `SFX-UI-010`, `SFX-UI-012`, `SFX-UI-004`; site `MUS-*` crossfades on travel |
| Back behaviour | Esc/Back closes map to previous screen (hub or excursion) |
| Edge cases | Rapid Travel ignored during 600 ms fade; Archive node only unlocked with `LVL-04-03`; returning to an already-restored site shows Restored layers and all gathered traces; no fast travel during a vignette (map unavailable) |
| Accessibility | Each node is a named button with state; route is decorative; locked reason is text; reduce motion removes map unfold overshoot and dotted path draw; keyboard 2D navigation order hub→sites→Back |
| Analytics | None; no event for opening map in the 24-event schema |

### 7.15 `SCR-JOURNAL-01` — Journal — Requests
| Field | Content |
|---|---|
| Purpose / REQ | Recipe collection, best seals, re-brew, story replay access. REQ-007, REQ-011, REQ-012 |
| Preconditions | Hub or Pause |
| Layout / elements | Parchment book with tabs Requests / Ingredients / Story & Echoes (`AST-UI-004-*`); left list of 16 entries (locked silhouettes "After: [request]", available, completed with seals); right page: request title, client, story summary, rule strip, completed recipe line with bottle icons, best seal `AST-UI-011-*`, "Hint-assisted" tag if any, re-brew button (completed only), "View Story" button; filter chips All / Main / Echo; Back button |
| States | Tab loading, locked entry, available entry, completed 1/2/3 seals, re-brew mode note, empty filter result |
| Actions | Switch entry; Re-brew → `SCR-CRAFT-01` mastery mode; View Story → `SCR-STORY-01`; switch tab; Back → previous screen |
| Animations / sounds | `ANM-UI-007` tab, `ANM-UI-015` page turn, `ANM-UI-019` badge; `MUS-002` continues; `SFX-UI-009`, `SFX-UI-014` |
| Back behaviour | Esc closes Journal to previous screen |
| Edge cases | Locked entries reveal name/client only when unlocked; completed entry never loses best seal on re-brew; 150% text scrolls right page; journal state saved (last tab/entry) in settings, not slot |
| Accessibility | Entry list is a labelled listbox; recipe line is text-first ("Base Bottle of First Rain, Heart Hearthseed"); seals numeric; keyboard arrows/Home/End navigate; focus returns to prior entry on close |
| Analytics | `ANL-021` journal_opened once per open (tab, source_screen) |

### 7.16 `SCR-JOURNAL-02` — Journal — Ingredients
| Field | Content |
|---|---|
| Purpose / REQ | Browse 25 gathered ingredients and their stories. REQ-007, REQ-011, REQ-012 |
| Preconditions | Journal open |
| Layout / elements | 25-cell grid (gathered full colour bottle `AST-ING-###`, ungathered silhouette with "Not yet gathered" and source site name only); right page: bottle art, name, Essence/Temper icons + text, potency, description, story line, source site/chapter, "Used in recipes" list (locked until completed) |
| States | Gathered, ungathered, filtered by Essence or site, focused |
| Actions | Select entry; filter tabs All / by Essence / by site; switch to other Journal tabs; Back |
| Animations / sounds | `ANM-UI-007`, `ANM-UI-015`; `SFX-UI-009`, `SFX-UI-014` |
| Back behaviour | Esc closes Journal |
| Edge cases | Ungathered entries never reveal story or exact trace location beyond site name; filters with no entries show "No ingredients here yet — visit [site]."; no spoilers in silhouettes |
| Accessibility | Grid announced as 25 items with position; icons have text; no colour-only filters; keyboard grid navigation (arrows) supported |
| Analytics | `ANL-021` only on Journal open, not per tab switch (tab change included as parameter? Keep `ANL-021` once per open; tab switching no new event) |

### 7.17 `SCR-JOURNAL-03` — Journal — Story & Echoes
| Field | Content |
|---|---|
| Purpose / REQ | Replay 40 story beats, view Echo Shards/endings, replay final choice. REQ-008, REQ-009, REQ-012 |
| Preconditions | Journal open |
| Layout / elements | Three sections in scrollable parchment: **Story Beats** list of 40 rows (number, title/first words, seen/skipped icon, Replay button); **Echo Shards** 8 slots (2 per site) with lore text when collected; **Endings** two emblem cards (`AST-UI-022-open_spring` / `-many_hands`) with "Seen/Not seen", and after either ending a **Replay Final Choice** primary button; Back button |
| States | Before ending, after Ending A, after Ending B, both endings, Echo Shard uncollected/collected, beat unseen/seen/skipped |
| Actions | Replay beat → `SCR-STORY-01` (replay mode, no state change); Replay Final Choice → `SCR-STORY-05` from pre-choice snapshot; Back |
| Animations / sounds | `ANM-UI-015`, `ANM-UI-007`, `ANM-UI-019`; `SFX-UI-009`, `SFX-UI-012` |
| Back behaviour | Esc closes Journal, or exits replay mode |
| Edge cases | Replay Final Choice never resets ingredients/recipes/seals/Echoes and never deletes the previous ending flag; if no ending yet, the Replay Final Choice button is hidden (not disabled with a lock, simply absent with caption "The final choice appears after the Original Essence."); Echo Shard lore never gates anything |
| Accessibility | Replay buttons are labelled with beat number and speaker; ending emblems have equal-size cards and text; keyboard list navigation; reduced motion no page-turn animation |
| Analytics | `ANL-017` story_beat_shown when a beat replay opens (source=journal, beat_id); `ANL-018` if skipped |

### 7.18 `SCR-STORY-01` — Story Beat Dialogue Overlay
| Field | Content |
|---|---|
| Purpose / REQ | Deliver every 2-line beat, skippable and replayable. REQ-008, REQ-012 |
| Preconditions | Request intro/outro, chapter card, prologue, Echo intro/outro, or Journal replay |
| Layout / elements | Bottom dialogue panel (parchment E2, max width 1400 px, 160 px tall) with speaker name, 2 lines max, portrait/pose sprite on the left or right, visible **Skip** button top-right, small Auto-advance toggle (default Off), "Replay" badge in replay mode; click/Space advances |
| States | First line, second line, complete waiting for advance, replay mode, skipped, auto-advance on |
| Actions | Advance (`Space`/`Enter`/left click/gamepad A); Skip (S/click/gamepad X); toggle Auto; never blocks on choice (no choices inside beats) |
| Animations / sounds | `ANM-UI-012` text reveal, `ANM-UI-013` skip, `ANM-UI-006` toggle; `SFX-UI-007`, `SFX-UI-008`, `SFX-UI-011`; optional character signature `SFX-CH-*` per beat start |
| Back behaviour | Esc = Skip (beat closes, recorded skipped); in Journal replay, Esc closes replay |
| Edge cases | Pressing advance rapidly never skips a line unintentionally beyond completing current text; app background resumes at same line; missing portrait falls back to name-only panel; 150% text expands panel upward; Auto-advance pauses while Pause is open or focus lost |
| Accessibility | Text-first; Skip is a real button reachable by Tab; Auto default Off; no timed advance without opt-in; reduced motion disables typewriter; captions = the text itself; `ANL-017`/`018` |
| Analytics | `ANL-017` story_beat_shown (beat_id, source, line_count=2); `ANL-018` story_beat_skipped (beat_id, source, line_reached) |

### 7.19 `SCR-STORY-05` — Final Choice
| Field | Content |
|---|---|
| Purpose / REQ | Present two equal, unhurried endings after the Original Essence; confirm one. REQ-009, REQ-012 |
| Preconditions | `LVL-04-03` brew ceremony complete, or Replay Final Choice from Journal |
| Layout / elements | Quiet Heartspring backdrop (`AST-ENV-S05-*`); title "What Kind of World Deserves to Exist?"; two equal cards side by side (560x640): **A — The Open Spring** (`AST-UI-022-open_spring`) and **B — The Many Hands** (`AST-UI-022-many_hands`), each with a 2-sentence plain description of what happens, no "recommended", "best", "true" or locked label; neither selected initially; buttons: **Choose This Path** (primary, enabled only after selecting a card; label changes to "Continue with The Open Spring" / "Continue with The Many Hands"), **Not Yet — Return to Shop** (secondary; available before confirm), Back disabled as cancel; confirm dialog `SCR-POPUP-04` shows the chosen ending name and "You can replay the other ending later from the Journal." Confirm / Cancel |
| States | No selection, A selected, B selected, confirm dialog, replay mode (shows currently seen ending badge but both remain selectable), reduced motion |
| Actions | Select card; Choose This Path → confirm; Confirm → `SCR-STORY-06` and set `ending_flag`; Cancel → back to choice; Not Yet → `SCR-HUB-01` (finale stays ready, nothing lost) |
| Animations / sounds | `ANM-SCR-010` transition, `ANM-UI-011`; `MUS-011` loop; `SFX-UI-001`, `SFX-UI-006` |
| Back behaviour | Esc = Not Yet (no choice made); confirm dialog Esc = Cancel |
| Edge cases | No default focus on either ending card? Focus starts on "Not Yet" as neutral; card selection explicit; rapid confirm debounced 600 ms; replaying does not erase previous ending flag until a new ending is confirmed; quitting before confirm leaves both endings open |
| Accessibility | Both cards identical size/visual weight; descriptions read fully; selection announced; no timer; keyboard Left/Right selects, Enter chooses, Escape returns; reduced motion static cards; sound-off fully text |
| Analytics | `ANL-020` ending_chosen on Confirm (ending_id=open_spring/many_hands, mode=first/replay, session) |

### 7.20 `SCR-STORY-06` — Ending & Epilogue
| Field | Content |
|---|---|
| Purpose / REQ | Deliver ending illustration, epilogue and return to post-game hub. REQ-009, REQ-012 |
| Preconditions | Confirmed ending choice |
| Layout / elements | Ending key scene using `AST-ENV-S05-HEART-A` or `-HEART-B`; ending title + emblem; 3–5 epilogue lines (ending lines `STB-030`/`031`, `STB-032`, optional Echo/festival lines); "Write to Journal" caption; buttons **Return to Shop** (primary) and **Replay the Other Ending** (secondary, opens `SCR-STORY-05` in replay mode), plus **Credits** (secondary) |
| States | Ending A, Ending B, epilogue text reveal, skipped to end, replay of a previously seen ending, reduced motion |
| Actions | Advance/Skip text; Return to Shop → `SCR-HUB-01` with R5; Replay the Other Ending → `SCR-STORY-05`; Credits → `SCR-MENU-03` |
| Animations / sounds | `ANM-SCR-010`, `ANM-FX-006`, `ANM-AMB-046`/`047`; `SFX-RWD-011`, `MUS-013`/`MUS-014`, then `MUS-015` on credits; `DM-016` |
| Back behaviour | Esc/Skip completes text; Return to Shop is always available after text/at end |
| Edge cases | App close mid-ending: ending flag already saved at Confirm; on relaunch the ending can be replayed from Journal; epilogue variant lines appear only for Echo Requests completed; no choice is marked "wrong" |
| Accessibility | Ending text is primary; illustration has descriptive alt; optional extra lines labeled "Echoes you carried"; both endings' buttons equal; reduced motion crossfade only; no flashing |
| Analytics | `ANL-020` already fired at confirm; `ANL-017` for epilogue beats if treated as beat; `ANL-023` session_end on exit to shop/quit |

### 7.21 `SCR-POPUP-01` — Pause
| Field | Content |
|---|---|
| Purpose / REQ | Safe pause, settings, help, quit to hub/desktop. REQ-005, REQ-012 |
| Preconditions | Esc/Start in hub/craft/excursion or focus loss |
| Layout / elements | Scrim 45% ink; popup frame `AST-UI-007-default` 760x720; title "Paused"; buttons Resume (primary), Settings, How to Play, Quit to Hub (secondary; saves first), Quit to Desktop (secondary); caption "Your brew and progress are saved." |
| States | Open, focus-lost auto-pause, reduced motion |
| Actions | Resume → previous state; Settings → `SCR-POPUP-02`; How to Play → `SCR-POPUP-03`; Quit to Hub → saves draft/flags → `SCR-HUB-01`; Quit to Desktop → exit (no confirm; progress saved) |
| Animations / sounds | `ANM-SCR-011`, `ANM-UI-011`; music ducks 6 dB; `SFX-UI-006` |
| Back behaviour | Esc/Start resumes; focus returns to previous control |
| Edge cases | Auto-pause on focus loss and controller disconnect; cannot open during ending confirm; rapid Resume debounced 300 ms; opening Pause during 1.6 s brew resolves brew deterministically on resume or immediately on quit-to-hub |
| Accessibility | Focus trapped in popup, Escape resumes, all buttons labelled, no timer, screen-reader announces "Paused"; reduced motion no scale animation; audio ducking independent of sound-off |
| Analytics | None |

### 7.22 `SCR-POPUP-02` — Settings
| Field | Content |
|---|---|
| Purpose / REQ | Audio, display, accessibility, controls and privacy settings; changes save immediately. REQ-012, REQ-019, REQ-020, REQ-021 |
| Preconditions | Main Menu or Pause |
| Layout / elements | Popup 1240x860 with left tab rail: Audio, Display, Accessibility, Controls, Data & Privacy; content area with controls; bottom buttons Close (primary) and Reset to Defaults (secondary + confirm). **Audio:** Master/Music/SFX sliders 0–100% (defaults 100/100/100), Haptics toggle (default Off). **Display:** Fullscreen toggle (default On), Window size preset (1280x720 / 1920x1080 / borderless native; default native), V-Sync toggle (default On; label "may affect frame pacing"), Brightness slider 80–120% (default 100%). **Accessibility:** Text Size segmented 100/125/150% (default 100), Reduced Motion toggle (default Off), High Contrast toggle (default Off), Colourblind-safe Palette toggle (default Off), Auto-advance Story toggle (default Off), Story Tips segmented First-time/Always/Off (default First-time). **Controls:** keyboard/gamepad binding reference, hold-free Listen option (default Off; Listen completes after 1.2 s hold or a single press when On), Vibration test button (if Haptics On). **Data & Privacy:** "Share anonymous gameplay analytics" toggle (default Off), "Open Privacy & Consent" button → `SCR-POPUP-05`, plain-language summary "No ads, no purchases, no personal data, no location" |
| States | Each tab, changed value (auto-saved indicator "Saved" 1.2 s), defaults restored, haptics test playing, slider dragging, focused |
| Actions | Change any control → apply immediately + save; Reset to Defaults → `SCR-POPUP-04` confirm → restore (not consent, not save data); Open Consent → `SCR-POPUP-05`; Close → previous screen |
| Animations / sounds | `ANM-UI-006`/`007`/`017`, `ANM-UI-016`; `SFX-UI-002`, `SFX-UI-011`, `SFX-UI-014`; `HAP-001` test |
| Back behaviour | Esc/Close returns to Pause/Menu; changes already saved |
| Edge cases | Turning off music/sfx mutes immediately; turning on reduced motion immediately stops ambient loops and particles; changing text size reflows open popup and preserves focus; haptics unavailable on keyboard/mouse → toggle stays visible with caption "Requires a controller"; full-screen change keeps resolution; no language selector (English launch) with caption "English at launch" |
| Accessibility | Every setting has an accessible label + current value; sliders keyboard-adjustable in 5% steps; toggles state read as on/off; 48 px hit areas; focus ring visible; reset confirmation cancel-default; reduced-motion preview applies live |
| Analytics | `ANL-022` setting_changed (setting, old_value, new_value) only if analytics consent is On; never logs free text (none exists) |

### 7.23 `SCR-POPUP-03` — How to Play
| Field | Content |
|---|---|
| Purpose / REQ | Explain the rules with 4 visual pages; replay tutorial. REQ-003, REQ-006, REQ-012 |
| Preconditions | Main Menu, Pause or first tutorial call |
| Layout / elements | Popup 1100x820; 4 tabbed pages: **The Request** (needs Essences + Temper, forbidden X), **Resonance** (Base/Heart/Finish/Cool tie rule with icon diagrams), **Dewdrops** (1 Answered / 2 Clean / 3 Resonant), **Listening** (hold 1.2 s at a trace, Echo Shards optional); each page has 2-line caption; "Replay Tutorial" button (starts `LVL-01-01` guided steps without resetting progress; only on a fresh or already-completed save), Skip tip; Close button |
| States | Page 1–4, replay mode, tutorial already completed (replay allowed), first-run tutorial (skip visible) |
| Actions | Switch page; Replay Tutorial → returns to `SCR-CRAFT-01`/hub with guided highlights re-enabled (does not clear save); Close → previous |
| Animations / sounds | `ANM-UI-007`, `ANM-UI-010`; `SFX-UI-014`, `SFX-UI-005` |
| Back behaviour | Esc/Close returns; no progress lost |
| Edge cases | Replay Tutorial from a completed save never resets recipes, seals or story; from mid-request, prompts for the current request if available or returns to Board; large text reflows diagrams to stacked |
| Accessibility | Diagrams have text equivalents; captions available as text; no animation-only instruction; keyboard tabs; reduced motion static diagrams |
| Analytics | None |

### 7.24 `SCR-POPUP-04` — Confirm Dialog
| Field | Content |
|---|---|
| Purpose / REQ | Confirm destructive or ending actions; Cancel is default. REQ-012, REQ-017 |
| Preconditions | New Game over occupied slot, Delete Save, Reset Settings, Ending confirm, Quit from Main Menu |
| Layout / elements | Popup 760x480; title (e.g., "Start a new game in Slot 1?"), 1–2 line body; buttons **Cancel** (primary/default focus) and **Confirm** (secondary styled with soft error/warning accent; ending confirm uses neutral primary "Continue with [ending]") |
| States | Destructive confirm, ending confirm, reset defaults, focused |
| Actions | Cancel → close with no change; Confirm → perform explicit action; ending-specific wording |
| Animations / sounds | `ANM-UI-011`, `ANM-UI-009`; `SFX-UI-006`, `SFX-UI-004` on focus confirm? No error sound on open |
| Back behaviour | Esc = Cancel |
| Edge cases | Confirm buttons debounced 300 ms (ending 600 ms); Enter activates focused default Cancel unless user explicitly focused Confirm; double click idempotent; app background leaves dialog open |
| Accessibility | Dialog role, focus trapped, labelled title/body, default focus Cancel, Escape cancels, destructive action never colour-only (text says exactly what will happen) |
| Analytics | None |

### 7.25 `SCR-POPUP-05` — Consent & Privacy
| Field | Content |
|---|---|
| Purpose / REQ | Optional opt-in analytics; reject as easy as accept; reopen from Settings. REQ-019, REQ-021, REQ-022 |
| Preconditions | First launch before any analytics, or Settings → Open Privacy & Consent |
| Layout / elements | Popup 980x760; title "A Small Note About Privacy"; plain-language text: "Potion Merchant has no ads, no purchases and no accounts. With your permission, it can send anonymous gameplay events (such as which request you started or finished) to help us fix confusing parts. Nothing is sent unless you turn this on. You can change this any time in Settings."; one toggle "Share anonymous gameplay analytics" default **Off**; inline "What is collected" expandable list (18 event names in plain words, no PII); buttons **Continue Without Sharing** (primary, default focus; label changes to "Save Choice — Keep Analytics Off" if visited later and off) and **Save Choice** (secondary; enabled only when toggle changed); no close X on first run; on reopening, Close available |
| States | First run Off (default), toggled On, reopening Off, reopening On, saving |
| Actions | Toggle; Continue Without Sharing → close, analytics disabled, no events sent; Save Choice → close, consent saved, `ANL-004` fires only if enabled; reopened close → previous |
| Animations / sounds | `ANM-UI-011`, `ANM-UI-006`; `SFX-UI-006`, `SFX-UI-011` |
| Back behaviour | Esc on first run = Continue Without Sharing (reject); on reopen = close without changing |
| Edge cases | App close before choice → next launch shows consent again; offline choice saved locally; toggling on then off before save = no consent; no dark pattern; reject button is primary and first focus; no analytics/ad/personalisation call before On |
| Accessibility | Plain-language text, focus trapped, toggle state announced, buttons labelled, no timer, no pre-ticked box, 48 px targets, 150% text scrolls body while buttons stay visible |
| Analytics | Nothing while Off. On save with consent On: `ANL-004` consent_changed (analytics=true, source=first_run/settings). No event when Off |

### 7.26 `SCR-POPUP-06` — Error Recovery
| Field | Content |
|---|---|
| Purpose / REQ | Friendly recovery from save/content/asset failure without data loss. REQ-017, REQ-012 |
| Preconditions | Boot validation failure, save corruption, missing content/asset, unexpected exception in a safe boundary |
| Layout / elements | Popup 860x560; title "Something didn't load — your other saves are safe."; body plain-language (no stack trace, no file path); buttons **Retry** (primary), **Use Backup Save** (secondary, only if valid `.bak` exists), **Quit to Desktop** (secondary); technical reference code optional in small caption, no PII |
| States | Save failure, content failure, asset failure, backup available, backup unavailable |
| Actions | Retry → revalidate/retry load; Use Backup → load `.bak` and show "Backup restored" toast; Quit → exit |
| Animations / sounds | `ANM-UI-011`; `SFX-UI-006` |
| Back behaviour | Esc does nothing destructive; focus on Retry |
| Edge cases | Repeated failure after 3 retries still offers backup/quit; backup missing disables (not hides) button with caption; error logged locally without PII; never auto-deletes a save |
| Accessibility | Plain language, no colour-only, focus trapped, status announced, 48 px targets |
| Analytics | `ANL-024` error_logged only if analytics consent On; category only (save_load/content/asset), no paths, no PII |

### 7.27 `SCR-POPUP-07` — Toast Layer
| Field | Content |
|---|---|
| Purpose / REQ | Non-blocking messages: save failure, assist offer, unlock notes, "Backup restored". REQ-003, REQ-012 |
| Preconditions | Any screen not in a blocking modal (assist offer only in Crafting) |
| Layout / elements | Top-centre stack (max 2) of toast cards 720x88 using `AST-UI-006-default`; icon + text; optional one or two buttons inside toast (assist: "Show a nudge" / "Not now"; save failure: "Retry"); auto-dismiss 4 s for informational, 8 s for assist, never auto-dismiss an action-required save failure |
| States | Info, assist offer, warning, action required, dismissing |
| Actions | Optional button → hint panel or retry; otherwise dismiss on click; does not steal focus unless action required; announced via live region |
| Animations / sounds | `ANM-UI-016`; `SFX-UI-007` |
| Back behaviour | Esc closes toast if focused, else passes to underlying screen |
| Edge cases | Never blocks input; max 2; assist offered once per request per session after 3 fizzles; no purchase/ad toast exists; reduced motion crossfades only |
| Accessibility | Live-region announce (polite); text meets contrast; buttons 48 px; no time-limited critical toast |
| Analytics | `ANL-014` when assist offer is shown (request_id, fizzle_count=3) |

## 8. Icon and asset inventory (summary; full rows in `asset-engine.md`)

| Group | Asset IDs | Count | Notes |
|---|---|---|---|
| Environment | `AST-ENV-SHOP-FAR/MID/NEAR/FG`, `AST-ENV-SHOP-R1..R5`, `AST-ENV-S01..S04-{FAR,MID,NEAR,FG}-{D,R}`, `AST-ENV-S05-{FAR,MID,NEAR,FG}`, `AST-ENV-S05-HEART-A/B` | 47 | 4 layers per world + shop overlays + S05 + ending overlays |
| Characters | `AST-CH-001..CH-011` pose sprites (43) | 43 | 11 characters; see `art-assets.md` for pose list |
| Ingredients | `AST-ING-001`–`AST-ING-025` | 25 | 512x512 bottle illustrations |
| Objects | `AST-OBJ-001`–`AST-OBJ-007` with state suffixes | 20 | Alembic, ring, trace, shard, lens, cabinet, well |
| VFX atlases | `AST-VFX-001`–`AST-VFX-007` | 7 | Particle atlases |
| UI / branding | `AST-UI-001`–`AST-UI-022` with state suffixes | 86 | Buttons, frames, cards, icons, map nodes, logo, splash, menu |
| Fonts | `AST-FONT-001`, `AST-FONT-002` | 2 | Source-only OFL fonts |
| Generated store art | `AST-STORE-001`–`AST-STORE-003` | 3 | Cover, capsule master, trailer thumbnail |
| Real captures | `AST-SHOT-001`–`AST-SHOT-006`, `AST-VIDEO-001` | 7 | Source-only, captured at beta |

**Naming convention:** `ast_<area>_<id>_<state>` for files (e.g., `ast_ui_001_default.png`, `ast_env_s01_far_d.png`, `ast_ch_007_laugh.png`, `ast_ing_001.png`). **Atlas plan:** UI_ATLAS 2048 max, ING_ATLAS 2048, OBJ_ATLAS 2048, ENV per-site atlases 4096 max (4 px padding, no mipmaps, sRGB); character sprites in CH_ATLAS 4096 max. **Compression:** BC7 high-quality Windows/Deck; PNG source masters retained; no crunch. **Placeholder policy:** prototype may use `TEMP-ASSET-001`–`TEMP-ASSET-012` greybox/placeholder sprites, never shipped; every placeholder maps to its final AST/ANM/SFX ID and zero `TEMP-ASSET` may remain at beta.

## 9. Unity scene and prefab plan

- **Scenes:** `Boot` (SCR-BOOT-01, validation, service bootstrap) → `MainMenu` (SCR-MENU-01/02/03 + Settings/Consent popups) → `Hub` (SCR-HUB-01, SCR-BOARD-01, SCR-CRAFT-01/02, SCR-RESULT-01/02, SCR-JOURNAL-01..03, SCR-MAP-01, SCR-STORY-01/05/06 as overlays) and `Excursion` (per-site additive content loaded via Addressables; `SCR-EXP-01/02`). Pause/Popups/Toasts live on a persistent `UIOverlay` scene/canvas loaded from Boot.
- **Prefab list:** `PF_UI_PrimaryButton`, `PF_UI_SecondaryButton`, `PF_UI_IconButton`, `PF_UI_Toggle`, `PF_UI_Slider`, `PF_UI_Tab`, `PF_UI_RequestCard`, `PF_UI_IngredientShelfCard`, `PF_UI_ResonanceRing`, `PF_UI_Popup`, `PF_UI_Toast`, `PF_UI_MapNode`, `PF_UI_StoryPanel`, `PF_UI_ConfirmDialog`, `PF_Hub_Room`, `PF_Craft_Alembic`, `PF_Exp_Trace`, `PF_Exp_EchoShard`, `PF_Character`. Each owned by the UI or presentation assembly in `technical-plan.md`.
- **Canvas structure:** Screen Space – Camera for world-affecting overlays? Use Screen Space – Overlay for menus/popups with CanvasScaler (Scale With Screen Size, 1920x1080, match 0.5); safe-area root padding 48 px; sorting orders: World 0, HUD 100, Panels 200, Popups 300, Toasts 400. World Space not used for UI.
- **UI navigation stack:** `ScreenStack` (root full screens) + `PopupStack` (modals; input blocked to below; Esc closes top) + `ToastLayer` (never blocks). Focus restore on pop.
- **Layer/sort hierarchy:** `EnvFar` (-100), `EnvMid` (-50), `EnvMidOverlay` (20), `EnvNear` (0), `Props` (5), `Characters` (10), `VFX` (30), `EnvFg` (40), `EnvOverlay` (60); parallax factors in `art-assets.md`.
- **Folder structure:** `Assets/Scripts/{Domain,Application,Infrastructure,Presentation,Content,Editor,Tests}`, `Assets/Art/{Env,Characters,Ingredients,Objects,UI,VFX}`, `Assets/Audio/{Music,SFX,Ambience}`, `Assets/Data/{Requests,Ingredients,Story,Localization}`, `Assets/Prefabs`, `Assets/Scenes`, `Assets/Addressables`, `Assets/ThirdParty`, `Assets/Tests`. Addressables: `Group_Always` (UI, fonts, hub base, menu, MUS-001/002/003/009/010/011), `Group_Site01`…`Group_Site04`, `Group_Archive`, `Group_Store` (store art excluded from runtime). Unload site group when leaving unless next request outcome needs it; pool UI and VFX.
- **Button/panel components:** `PF_UI_PrimaryButton` = Image (`AST-UI-001-default`) + Button + TMP label + `PressTravel` (10 px, 80 ms) + `FocusRing` + `UISoundEmitter`; `PF_UI_Panel` = 9-slice `AST-UI-006-default` + `ElevationShadow` + `CanvasGroup`; consistent elevation tokens from §3.

## 10. UI acceptance criteria

- [x] Every screen/popup/overlay/state has an ID, layout, elements, states, actions, back behaviour, edge cases, analytics and accessibility notes (27 defined + 7 N/A categories).
- [x] Every interactive element references an asset ID or typography token; no flat unshaded final rectangles.
- [x] Every component lists default/pressed/disabled/focused/hover/selected/error states where relevant, with depth tokens and `ANM`/`SFX` IDs.
- [x] 2.5D look is applied consistently through the elevation stack and `AST-UI-*` frames.
- [x] Dopamine colour-combo VFX are wired to seal/outcome/restoration components and referenced by `DM` rows.
- [ ] All layouts pass the 6-resolution matrix without overlap or clipping at 100/125/150% text — **HOLD** until Unity layout tests; rules specified in §5.
- [x] Text remains readable at 150% by design rules (reflow/scroll/clamp rules in §4–5); runtime verification in `test-notes.md`.
- [x] No colour-only information, no unsafe flashing; all states have shape/text backups.
- [x] All sounds, animations and analytics IDs used here exist in `animation-audio.md` and `analytics-privacy.md`.
- [x] First-launch overlays comply with ethics: only opt-in consent, default off, reject primary; no ads/purchases.

**Compliance note:** No purchase, ad, subscription, daily-timer, streak, loot-box or social-pressure UI exists. Consent is optional with reject as the primary/default action and no analytics before consent. The final choice presents two equal endings with no default, timer or recommended label.
