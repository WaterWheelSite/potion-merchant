# Technical Plan — Potion Merchant (Unity)

Owner: `modules/unity-engineering.md` · Version 1.0.0 · General standards: `references/unity-production-standards.md` · Status: design complete; no Unity project exists in this repository yet (design/implementation-plan package only).
Numbers are `ASM` until measured on target hardware. No build, test execution or performance measurement is claimed.

## 1. Technical baseline

| Item | Decision | Exact version or rule | Reason | Owner |
|---|---|---|---|---|
| Unity version | Unity 6 LTS | **6000.3.x LTS**; org pipeline `unity-publishing-pipeline` cites 6000.3.30f1, so prefer that patch if still current; pin exact patch in `ProjectSettings/ProjectVersion.txt` at project start and record it in build notes | Stability, LTS support, 2D URP support | Tech lead |
| Render pipeline | URP with **2D Renderer** (`Renderer2D`, Light2D optional) | URP 17.x matching Unity 6000.3 LTS; pin exact package in `Packages/packages-lock.json` | Layered 2D sprites, 2D lights, low overhead on Steam Deck | Tech lead |
| Scripting backend | IL2CPP, 64-bit Windows Standalone | IL2CPP for release; Mono allowed for Editor/PlayMode only | Performance, stripping, platform compatibility | Tech lead |
| API compatibility | .NET Standard 2.1 | Per Unity 6 LTS defaults | Package compatibility | Tech lead |
| Minimum OS | Windows 10 64-bit (build 19041+) and SteamOS 3.x on Steam Deck | Verify current Steam requirements (`POL-001`, `POL-002`); target DirectX 11 / Vulkan | Store minimums | Tech lead |
| Input | Unity **Input System** package | 1.11.x (verify lock); actions in `.inputactions` asset; keyboard/mouse + gamepad schemes; rebinding data saved | Device parity and intent routing | Tech lead |
| UI text | TextMeshPro (TMP) | 3.x bundled with Unity 6; TMP font assets for Fraunces and Nunito Sans | Crisp scaling, fallback, localization | UI dev |
| Localization | Unity Localization package (or keyed StringTable with the same API) | 1.5.x (verify lock); English `en` table as launch language | Keyed strings, no baked text | UI dev |
| Addressables | Unity Addressables | 2.x (verify lock); groups `Group_Always`, `Group_Site01..04`, `Group_Archive` | Site streaming and unload | Tech lead |
| 2D/3D tools | Sprites, UGUI Canvas, SpriteRenderer, optional Light2D | No runtime 3D meshes; no Cinemachine dependency (small custom `CameraRig`) | Matches layered 2D 2.5D look | Tech lead |
| Data format | Authored JSON (`potion-request/1`, `ingredients/1`) copied to `Assets/Data/Content/`; runtime C# DTOs; ScriptableObjects only for Unity-side tuning constants if needed | Stable IDs, validated before import and at Boot | Single source of truth | Tech lead |
| Testing | Unity Test Framework (EditMode + PlayMode) | 1.4.x (verify lock); NUnit; plus Python content/package validators in `tools/` | Automated regression | QA lead |
| Version control | Git, branch `main`, feature branches, `.gitignore` for Unity generated folders; LFS for future large source art/audio if needed | No generated Library/Temp/Build in repo | Reproducibility | Tech lead |
| Audio | Unity AudioSource pooling + AudioMixer | 5 groups (Master, Music, SFX, UI, Ambience); 24-voice cap; see `animation-audio.md` | Mix control and focus handling | Audio dev |
| Analytics | Abstract `IAnalyticsSink`; no-op when consent Off; optional HTTP sink added only if a compliant endpoint is approved | No vendor/SDK named; see `analytics-privacy.md` | Consent-gated, offline-safe | Tech lead |

## 2. Architecture and assemblies

Dependency direction: `Presentation → Application → Domain`; `Infrastructure → Application/Domain`; `Content → Domain` (data DTOs); `Domain` has **no UnityEngine reference**.

| Assembly | Contents | May reference | Must not reference |
|---|---|---|---|
| `PotionMerchant.Domain` | `ResonanceEvaluator`, `IngredientDef`, `RequestRule`, `BrewResult`, `DewdropRating`, `Temper`, `Essence`, save-state value types, `ProgressionRules`, `HintEngine` | none (pure C#) | UnityEngine, UI, I/O |
| `PotionMerchant.Application` | `QuestService`, `CraftingService`, `HintService`, `ProgressionService`, `EndingService`, `StoryService`, `JournalService`, `GameFlowService` | Domain | UnityEngine UI, platform types |
| `PotionMerchant.Infrastructure` | `SaveService` (files, atomic write, CRC32, migrations), `ContentRepository` (JSON load/validate), `SettingsStore`, `AnalyticsService`, `PlatformServices`, `LogService` | Application, Domain, System.IO | UI, scene objects |
| `PotionMerchant.Presentation` | MonoBehaviours, UGUI screens, `ScreenStack`, `PopupStack`, `FocusRouter`, `ResonanceRingView`, `ParallaxStage`, `SpriteAnimator`, `AudioDirector`, `CameraRig`, `DevCheatMenu` (editor/dev only) | Application, Domain, Infrastructure, Content | Direct rule logic (never re-implements evaluator) |
| `PotionMerchant.Content` | DTOs and JSON schema constants shared with validators; generation-time content revision | Domain | Runtime services |
| `PotionMerchant.Editor` | Content import/validation menu, Addressables build hooks, schema checks | all editor-side | — |
| `PotionMerchant.Tests` (EditMode + PlayMode) | Domain tests, save migration fixtures, content validation tests, UI-flow smoke tests | all | — |

**Scenes and loading:** `Boot` (persistent services, content validation, save/settings load, `SCR-BOOT-01`) → `MainMenu` (menu/save/credits popups) → `Hub` (hub, board, request card, crafting, hint, summary, chapter card, journal, map, story, finale overlays) → `Excursion` (additive per-site content from Addressables; `SCR-EXP-01/02`). `Boot` stays loaded as the service scene; UI overlay canvas lives in `Boot` and is reused by `ScreenStack`. Loading threshold: show loading card if a transition exceeds 150 ms; scenes load asynchronously with a progress bar only after 300 ms (no flicker). Addressables site groups unload on return to hub except the hub group; pools for VFX, toasts, bottle cards, and popup instances.

**Object pooling and events:** pooled `BottleView` cards (max 25), VFX particle systems (7 pooled roots), toasts (max 2 active), popups (one instance per type). All C# events unsubscribed in `OnDisable`; no per-frame LINQ or string concatenation in gameplay; letter-by-letter text reveal uses a preallocated char buffer or TMP `maxVisibleCharacters`.

### 2.1 Key systems (3-digit `SYS-001`–`SYS-018`; note UI flow states use 2-digit `SYS-01`–`SYS-18` in `mechanics.md`)

| System | Responsibilities | Interface / events | Failure and offline behaviour | Test hooks |
|---|---|---|---|---|
| `SYS-001` Input | Read devices, map to intents, rebind, focus navigation | `IInputSource`, `IntentRouter` events (`Move`, `Confirm`, `Cancel`, `Pick`, `Place`, `Remove`, `Decant`, `Hint`, `Journal`, `Map`, `Pause`, `Skip`) | Missing gamepad falls back to keyboard/mouse; disconnect raises `DeviceLost` → auto-pause; all offline | `FakeInputSource` in PlayMode tests; input replay scripts |
| `SYS-002` Content repository | Load/validate ingredients, requests, sites, story keys, hints; build lookup tables | `IContentRepository.GetRequest(id)`, `.GetIngredient(id)`, `.ValidateAll()` | Validation failure → `SCR-POPUP-06`; never start a request with missing references; falls back to last known-good JSON in StreamingAssets | `validate_content.py` + PlayMode boot test with invalid fixture |
| `SYS-003` Resonance evaluator | Pure deterministic rule engine and Dewdrop rating | `ResonanceEvaluator.Evaluate(IReadOnlyList<string> selected, RequestRule rule, IngredientCatalog catalog) → BrewResult` | Never throws for valid schema; returns `BrewResult.Invalid(reasons)`; final tie rule Base slot | EditMode exhaustive tests; 100-run hash; fixture table in `mechanics.md` §3.2 |
| `SYS-004` Crafting service | Owns current request draft, slot operations, Decant lock, fizzle state, best seal update | `BeginRequest`, `Place`, `Remove`, `Swap`, `Reset`, `Decant → BrewResult`, `ConfirmOutcome` | Draft saved after each change; app background resolves `SYS-06` directly; no partial state | PlayMode craft flow; service unit tests |
| `SYS-005` Hint service | Build Nudge/Point/Plan from request JSON + live status; choose safe Point | `GetHint(tier, requestId, selected) → HintContent`, `GetAssistOfferState(requestId, fizzleCount)` | Missing hint data → generic Nudge + live status; never blocks Decant or suggests a forbidden ingredient | EditMode hint tests vs canonical; PlayMode hint UI |
| `SYS-006` Progression/quest service | Unlock graph, request availability, chapter completion, restoration flags, endings | `CompleteRequest(id, BrewResult)`, `IsUnlocked(id)`, `GetNextRequest()`, `ChooseEnding(id)` | Idempotent by request ID; `best_dewdrops = max`; missing/invalid IDs ignored with error log; no currency | EditMode unlock-graph tests; save/load roundtrip |
| `SYS-007` Excursion/gather service | Walk bounds, Memory Trace hold state, gather idempotency, Echo Shards | `TryGather(traceId) → GatherResult`, `CollectShard(shardId)` | Marks saved immediately; duplicate gather returns AlreadyGathered with no error; no fail state | PlayMode excursion tests; hold-cancel tests |
| `SYS-008` Story service | Beat playback, skip/replay flags, localization keys, auto-advance | `ShowBeat(beatId, source)`, `SkipBeat`, `OnBeatClosed` | Missing key falls back to key name and logs error category; beat flags saved even on skip | EditMode story-key/structure tests; PlayMode overlay |
| `SYS-009` Save service | 3 slot files, settings, CRC32, atomic write, backup, migration | `LoadSlot(i)`, `SaveSlot(i, state)`, `DeleteSlot(i)`, `SaveSettings`, `GetBackupInfo` | Primary corrupt → valid `.bak`; both corrupt → slot "Unreadable" (no auto-delete); write failure keeps old save + toast; atomic temp+replace | Fault-injection fixtures; kill-mid-write simulation; migration fixtures |
| `SYS-010` Settings service | Audio/display/accessibility/consent/tips values; applies live; persists | `Settings.Current`, `Changed` event, `ResetToDefaults`, `SetConsent` | Missing settings file → defaults (analytics Off, haptics Off, reduced motion Off); invalid values clamped | EditMode defaults/clamp tests; PlayMode apply tests |
| `SYS-011` Audio director | Music crossfade/adaptive layers, SFX variants/pitch, ducking, voice cap, focus mute, haptics | `PlayMusic(id)`, `PlaySfx(id, variant?)`, `SetMixGroup`, `Duck`, `PlayHaptic` | Missing clip logs category and continues silently (no crash); audio device loss recovers on focus; no gameplay rule depends on audio | EditMode voice-cap/ducking rules; PlayMode audio event tests; `FakeAudioOutput` recorder |
| `SYS-012` Presentation/UI manager | ScreenStack, PopupStack, focus, debounce, 300 ms guards, back handling, UI state binding | `PushScreen`, `OpenPopup`, `CloseTop`, `ShowToast`, `Focus` | Missing screen prefab → error popup; focus loss auto-pauses; modal trap; no dead ends | PlayMode UI flow + keyboard-only tests; focus snapshot tests |
| `SYS-013` Analytics wrapper | Consent gating, event schema, dedupe, queue cap 500, withdrawal clear, no-op when Off | `IAnalyticsSink.Track(name, params)`, `SetConsent`, `Flush`, `ResetInstallId` | Consent Off → no-op, no queue; send failure backs off and never blocks; offline safe | `TestAnalyticsSink`; no-pre-consent tests; queue cap tests |
| `SYS-014` Consent/privacy | First-run consent popup, reopening from Settings, persistence, withdrawal | `ConsentService.RequireChoiceIfNeeded()`, `SetAnalytics(bool)`, `Withdraw()` | Missing/corrupt consent → Off and show popup again; rejection as easy as accept; no analytics before On | PlayMode consent tests; analytics wrapper integration |
| `SYS-015` Localization | Key lookup, font fallback, pseudo-locale switch (QA), plural formatting | `ILocalization.Get(key)`, `SetLocale` | Missing key shows `[key]` and logs category; English fallback; no RTL support claimed | EditMode key coverage; pseudo-loc layout tests |
| `SYS-016` Accessibility | Text scale, high contrast, colourblind palette, reduced motion, hold-free Listen, haptics toggle, focus visuals | `AccessibilitySettings.Apply()`, `MotionReduced`, `ListenHoldRequired` | Defaults safe; applies live; never disables game controls; reduced motion overrides ANM rows | PlayMode visual token tests; reduced-motion checks; sound-off playthrough |
| `SYS-017` Platform/lifecycle | Focus loss/regain, minimize, gamepad disconnect, resolution/fullscreen, quit, OS file locations | `Lifecycle.OnFocusLost/OnFocusGained/OnQuit`, `IFilePaths` | Auto-pause + mute on focus loss; no progress loss; restart at saved state; stdin/desktop only | PlayMode lifecycle tests; manual alt-tab/Deck tests |
| `SYS-018` Diagnostics/recovery | Sanitized logs, error boundary, backup recovery flow, dev cheat gate | `LogService.Error(category, code, ex?)`, `RecoveryService.TryBackup()` | Never exposes raw paths/stack traces in UI; local logs sanitized; release strips dev menu | Error boundary tests; release-strip CI scan |

## 3. Data flow and content

- **Authoring source:** `.docs/gameplan/data/ingredients.json`, `sites.json`, `requests/LVL-*.json`. At project build, a copy step places them in `Assets/Data/Content/` and records `content_revision` (git SHA of the data files) in the build manifest.
- **Boot validation:** `ContentRepository.ValidateAll()` checks schema version, IDs, references, required/forbidden disjoint, canonical solution validity/3 Dewdrops, ingredient availability by chapter, hint presence, story beat keys, music IDs. On failure, `SCR-POPUP-06` with Retry/Quit; no gameplay starts half-valid.
- **Runtime flow:** `SCR-REQUEST-01` → `CraftingService.BeginRequest` loads the `RequestDef` + gathered ingredient catalog → UI `ResonanceRingView` calls `CraftingService.Preview(selected)` which calls the same `ResonanceEvaluator` (no second implementation in UI) → `Decant` freezes selection, evaluates once, enters `SYS-06` 1.6 s lock, then applies result through `SYS-006`/`SYS-009`. Hints call `SYS-005` using the same request def and selected list.
- **No hidden randomness:** `CraftingService` and `ResonanceEvaluator` use no random numbers. A `CosmeticRng` (seeded from `Environment.TickCount` or a QA seed) chooses SFX variants and particle offsets only; its seed never enters save/progression.
- **Data immutability:** DTOs loaded from JSON are immutable after validation; runtime state lives in `SaveState` and `RequestDraft`, never mutating defs.

## 4. Save system

**Files (local, per OS user, no cloud requirement at launch):**
- `slots/slot1.json`, `slot2.json`, `slot3.json` — 3 save slots.
- `settings.json` — global settings, accessibility, consent state, `install_id`, tips flags.
- `meta.json` — last-used slot, version, seen onboarding.
- Backups: `<file>.bak`; atomic temp: `<file>.tmp`.

**Save schema `potion-save/1` fields:**
`schema_version` (int), `slot_id` (1–3), `created_utc`, `updated_utc`, `playtime_seconds`, `chapter` (`CHP-01`..`CHP-04`), `current_request` (ID or null), `completed_requests` (map `LVL-*` → `{first_completed, best_dewdrops 1–3, hint_tier_max 0–3, fizzle_count, attempts}`), `ingredients_gathered` (set of `ING-*`), `traces_gathered` (set of trace IDs), `echo_shards` (set of `SHARD-01`..`SHARD-08`), `keepsake_flags` (`ING-001/003/009/013`), `unlocks` (set of `UNL-*`), `restorations` (set `R1`–`R5`), `beats_seen` (set `STB-*`), `beats_skipped` (set `STB-*`), `letters_seen` (1–4), `ending_flag` (`none|open_spring|many_hands`), `endings_seen` (set), `tutorial` (`{complete, step, tips_mode}`), `draft` (`{request_id, slots:[ingId|null x4], updated}`), `finale_ready` (bool), `last_screen` (`hub` only; transitions always resume to Hub or draft), `checksum` (CRC32 of canonical payload, not counted in size cap).
**Settings schema `potion-settings/1` fields:** `schema_version`, `master_volume`, `music_volume`, `sfx_volume`, `haptics`, `fullscreen`, `resolution_width/height`, `vsync`, `brightness`, `text_scale` (100/125/150), `reduced_motion`, `high_contrast`, `colourblind_palette`, `auto_advance`, `story_tips` (first_time/always/off), `hold_free_listen`, `analytics_consent` (bool default false), `install_id` (random UUID, resettable), `last_journal_tab`, `seen_version_notes`, `mute_on_focus_loss` (fixed true).

**Write rules:** JSON is serialized deterministically (stable key order) to UTF-8; CRC32 appended; write `file.tmp` → flush/close → if `file` exists copy to `file.bak` (replace) → atomic replace `file.tmp` → `file` (File.Replace on Windows, temp rename fallback). Maximum slot size **512 KB** (`ASM`; actual payload ≈20–40 KB); settings ≤64 KB. Debounce rapid selection writes to 500 ms; always save immediately on Decant resolve, Summary, gather, Echo Shard, story skip/seen, chapter restoration, ending confirm, settings change, Pause, focus loss, Quit.

**Load and recovery order:** parse primary → verify schema ≤ current and CRC → if invalid, try `.bak` with same checks → if `.bak` valid, load it, notify toast "Recovered from backup" (and restore primary on next save) → if both invalid, slot shows "Unreadable" with Retry/Start New/Delete (explicit confirm); never auto-delete. Save from a newer schema → "Made with a newer version — not loaded" and no overwrite. Missing file → empty slot.

**Migration:** `ISaveMigration { int FromVersion; SaveDocument Migrate(JsonObject doc); }`; chain sorted ascending. Example fixture: v0 (prototype-only) lacks `endings_seen`, `finale_ready`, `echo_shards`; migration v0→v1 adds `endings_seen=[]`, `finale_ready=false`, derives `echo_shards` from keys, clamps `best_dewdrops` 1–3, then re-serializes as v1. Every migration covered by an EditMode fixture test. Settings migration is independent (missing settings keys take defaults).

**Clock handling:** no timers, streaks, daily rewards, offline earnings or expiry exist. `created_utc`/`updated_utc` are display metadata only (save-slot "last saved" label); changing the system clock never changes unlocks, seals, ingredients or ending flags. If the displayed date is in the future, show "—" rather than a confusing date; logic unaffected.

**Offline / reinstall:** fully offline; saves are local. Reinstall restores nothing unless the platform's own optional cloud backup copies the save folder; no account or server restore is claimed. The game remains completable after a fresh start.

**Save tests (`TC-SAVE-001`–`008`):** fresh save, kill mid-write (temp orphan ignored), storage full/write failure preserves old save, primary corruption recovers `.bak`, both corrupt shows Unreadable, newer-version refuses load, migration v0→v1 fixture, rapid saves/clock forward-back no effect.

## 5. Determinism and repeatability

**N/A — deterministic rules only; no physics-dependent outcomes.** All movement is kinematic with authored bounds; no Rigidbody/Rigidbody2D is used for gameplay. The Resonance Evaluator is pure C# on enums/ints/strings with no culture-dependent comparisons (ordinal IDs, invariant formatting) and no floating point. A 100-run repeated hash test on every canonical, alternate and invalid fixture from `mechanics.md` §3.2 must produce identical `BrewResult` JSON on at least two device classes (dev PC + Steam Deck) (`TC-CORE-010`). Cosmetic RNG is isolated and never enters `BrewResult` or save state.

## 6. Performance budgets (`ASM`; measure with Unity Profiler and platform tools on real hardware)

| Metric | Min Windows (integrated GPU, 8 GB RAM) | Recommended Windows (GTX 1650-class, 16 GB) | Steam Deck (1280x800, 16 GB) | Notes |
|---|---|---|---|---|
| Target FPS | 60 target, never below 30 | 60 | 60 target, never below 30 | Floor 30 measured in hub/excursion/crafting |
| Draw calls (peak) | ≤250 | ≤300 | ≤200 | URP 2D batching, atlases, 4-layer parallax only |
| Working memory (RSS) | ≤1.5 GB | ≤2.0 GB | ≤1.5 GB | Unload site Addressable group on hub return |
| Texture memory | ≤300 MB | ≤320 MB | ≤280 MB | BC7, runtime 2560x1440 env, 2048 UI atlases |
| Audio memory | ≤80 MB | ≤80 MB | ≤80 MB | OGG streaming/compressed in memory |
| Build / install size | ≤1.8 GB | ≤2.0 GB | ≤2.0 GB | Verify Steam depot limits (`POL`) |
| Cold start to Main Menu | ≤6 s | ≤5 s | ≤8 s | First launch may be +2 s for shader/font cache |
| Hub/overlay load | ≤2 s | ≤1.5 s | ≤2.5 s | No full scene reload for overlays |
| Site excursion load | ≤3 s | ≤2 s | ≤3 s | Addressable group load + fade |
| Adjust/Reset after Soft Fizzle | ≤0.2 s to editable (target <1 s recovery) | same | same | No reload; state-preserving |
| GC allocation in gameplay | ≤1 KB/frame | ≤1 KB/frame | ≤1 KB/frame | Pool VFX, cards, popups; no LINQ in hot paths |
| Frame time p95 (60 FPS target) | ≤16.6 ms with occasional ≤33 ms spikes only on load | same | same | Never sustained below 30 FPS |
| 30-minute soak | no leaks, stable FPS, memory drift ≤50 MB | same | same, plus battery/heat check | Required before release (`TC-PERF-004`) |
| Startup/Addressables memory warning | release pooled groups, fall back to lower particle count (`reduce_particles` flag) | same | same | Memory-warning handler logs category and continues |

Also verify: controller input latency (press feedback ≤100 ms), alt-tab/focus-loss resume ≤150 ms, and no hitching when opening Journal with all 16 recipes loaded.

## 7. Platform adaptation

| Platform | Build format and size rule | Session expectation | Features trimmed | Input | Ads/IAP differences | Save/lifecycle notes |
|---|---|---|---|---|---|---|
| Windows 10/11 x64 (Steam) | 64-bit IL2CPP Standalone, zip/depot ≤2.0 GB; exact Steam rules verify `POL-001` | 15–25 min sessions, 4–6 h full game (`ASM`) | None; full 16 requests, 2 endings | Keyboard + mouse, gamepad; full parity | No ads/IAP anywhere | Save folder under `%USERPROFILE%/AppData/LocalLow/<company>/PotionMerchant/`; focus loss auto-pauses + mutes; borderless/fullscreen; no network requirement |
| Steam Deck (SteamOS 3.x) | Same Windows build via Proton or native Linux build decided at project start; verify current Steam Deck requirements `POL-002` | Handheld 1280x800, 15–25 min sessions | Same content; `reduce_particles` flag available if FPS floor threatened; 1280x800 target defaults | Built-in controller; full gamepad flow, on-screen glyphs; touch keyboard not required | No ads/IAP | Auto-pause on sleep/overlay; save-safe at any moment; 30-min battery/heat soak; text 100% default, 150% supported |

No mobile, web, console or VR build is in scope. Policy rows for Windows/Steam/Deck are in `registers/policy-register.md` (`POL-001`–`POL-010`); all platform rules say "verify current platform policy".

## 8. Build, CI, release and rollback

**Versioning:** SemVer `MAJOR.MINOR.PATCH` + build number; content revision (data git SHA) and prompt-pack hash recorded in `build-manifest.json` inside the artifact; tags `v<version>`.
**Artifact names:** `PotionMerchant_<version>_Win64_<gitSha7>.zip`, `PotionMerchant_<version>_SteamDeck_<gitSha7>.zip` (if separate), `PotionMerchant_<version>_symbols_<gitSha7>.zip`. Build metadata includes Unity version, package lock hash, content revision, addressables catalog hash.

**Reproducible build steps (target pipeline):**
1. `python tools/build_content_data.py` (if content source changed) and `python tools/validate_content.py`.
2. `python tools/build_assets.py` and `python tools/validate_package.py` (design data / prompt coverage).
3. Unity batch mode: import project, run `PotionMerchant.Editor.CI.ValidateContent` (copies JSON to `Assets/Data/Content`, validates).
4. Run EditMode tests (`-runTests -testPlatform EditMode`).
5. Build Addressables (content update build; catalog hash recorded).
6. Build StandaloneWindows64 (IL2CPP, `-buildTarget StandaloneWindows64 -executeMethod PotionMerchant.Editor.CI.BuildWindows`).
7. Run PlayMode smoke tests / automated replay bot on the player build.
8. Artifact audit: scan for `DevCheatMenu`/debug symbols, verify no `TEMP-ASSET`, verify size ≤2.0 GB, verify `build-manifest.json`, compute checksums.
9. Upload artifact to CI storage; Steam depot upload / SteamPipe deployment only after QA sign-off.
The org `unity-publishing-pipeline` can be configured for headless orchestration/audit (`CONFIGURE` in reuse register); its Windows/Steam profile must be proven for this game.

**CI gates:** compile clean; content validator 0 errors; EditMode suite pass; PlayMode smoke 12/12; package validator 0 errors; asset/prompt coverage 0 missing; no open P0/P1; size/perf budgets within limits or documented exception; ethics audit still PASS; manual QA sign-off checklist; release notes + known issues.

**Branching and review:** `main` protected, feature branches, PR review by one other team member, CI green required; no direct pushes to `main`; commits use the user's configured git identity only (no tool branding/attribution). Document decisions in `registers/decision-log.md`; architecture changes update this plan and affected tests.

**Rollback / kill switches:** Steam supports rolling back to a previous depot build; keep last two good builds uploaded. Local feature flags: `analytics_enabled` (requires consent), `request_enabled[LVL-*]` (disable a broken request; if it was the gate, next main request unlocks temporarily), `story_beat_enabled`, `reduce_particles`, `safe_mode`. Save schema is forward-compatible only: never ship a save-schema bump without a migration and a rollback note; content IDs remain stable. A rollback build must still load saves created by the newer build or show a clear non-destructive message. Release notes tell players how to report issues.

## 9. Debug / cheat menu (QA/dev only)

`DevCheatMenu` (Editor + `DEVELOPMENT_BUILD` only, opened with **F9** in dev builds; no player-facing hint):
- Unlock all requests / set chapter (1–4) / reset progression.
- Grant all 25 ingredients, all Echo Shards, all Keepsakes.
- Jump to `LVL-04-02`, `LVL-04-03`, `SCR-STORY-05`, ending A/B.
- Set/force best Dewdrops 1–3 on selected request.
- Show `ResonanceEvaluator` trace (Temper counts, tie winner, clean/minimal flags) and current save state JSON.
- Simulate fizzles (3x) to trigger assist; force hint tier.
- Save fault injection: corrupt primary, corrupt both, orphan `.tmp`, newer schema, storage full (simulated).
- Show FPS/draw calls/memory overlay; set cosmetic seed; toggle reduced motion/high contrast/colourblind palette.
- **Release strip:** all code wrapped in `#if UNITY_EDITOR || DEVELOPMENT_BUILD`; CI runs a symbol/string scan (`DevCheatMenu`, `ForceDewdrops`, `GrantAll`) on the release artifact and fails if found; manual check confirms F9 does nothing in release. Debug overlay is never enabled by a player setting.

## 10. Coding standards and hygiene

- C# nullable enabled in Domain/Application; no `public` mutable fields on MonoBehaviours; `[SerializeField] private`; explicit access modifiers; file-per-type for domain/service classes; namespaces match assemblies.
- No magic numbers in rule code: essence names/temper strings are enums in Domain; content numbers live in JSON; UI timing constants grouped in `UiTiming` (80/160/180/300/600/1200/1400/1600 ms).
- Logging: `LogService` levels `Debug` (dev only), `Info` (sanitized), `Warning`, `Error(category, code)`; no `Debug.Log` in release hot paths; never log PII/paths/tokens.
- Error handling: domain never throws for invalid player input; infrastructure boundaries catch I/O/parse errors and return typed results; UI shows plain-language recovery, never raw exceptions.
- Third-party packages/versions and licences: Unity packages (companion licence), fonts (OFL 1.1), any tools; recorded in `release-legal.md` licence register. No vendor analytics/ad/IAP SDK is included.
- Git: small commits with clear messages, no generated Unity folders, no secrets, LFS policy for future large art/audio, content JSON review by designer + developer.

## 11. Technical acceptance criteria

- [x] Unity version (6000.3.x LTS preference, pin at start), render pipeline (URP 2D Renderer), packages, and reproducible build steps are recorded.
- [x] Every system (`SYS-001`–`SYS-018`) has responsibility, interface/events, failure/offline behaviour and test hooks.
- [x] Ads, purchases, analytics, consent and notifications sit behind interfaces; ads/purchases/notifications do not exist; core gameplay runs fully offline and analytics is no-op without consent.
- [x] Save is atomic with backup, CRC32, schema version and migration chain; clock manipulation has no effect; corruption recovery is defined.
- [x] Physics determinism is explicitly `N/A — deterministic rules only`; pure C# evaluator with 100-run hash test specified.
- [x] Performance budgets include 60 FPS target / 30 FPS floor, memory, load times, build size, GC and 30-minute soak for Min Windows, Recommended Windows and Steam Deck.
- [x] Platform adaptation table covers every target platform (Windows, Steam Deck); policy entries exist in `POL`.
- [x] Debug/cheat menu is listed and proven stripped by CI scan + manual check.
- [x] Multiplayer is not requested; no networking module exists and none is designed.
- [ ] Unity project, build steps and budgets are executed and measured — **HOLD** until the Unity project and build exist (`OQ-007`).

**Compliance note:** The architecture keeps gameplay offline and deterministic, hides analytics behind an off-by-default consent gate, stores saves locally with recovery, and strips debug tooling from release. No network, ad, purchase, notification or social dependency exists.
