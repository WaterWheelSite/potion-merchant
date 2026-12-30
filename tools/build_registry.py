#!/usr/bin/env python3
"""Build registers/id-registry.md and registers/traceability.csv from the package docs/data."""
import csv
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOCS = os.path.join(ROOT, ".docs", "gameplan")
REG = os.path.join(DOCS, "registers")
sys.path.insert(0, HERE)
import asset_specs as S  # noqa: E402


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def table_rows(text, id_pattern):
    """Yield (id, cells) for markdown table rows whose first cell contains the ID."""
    out = []
    rx = re.compile(r"`(" + id_pattern + r")`")
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not cells:
            continue
        m = rx.search(cells[0])
        if m:
            out.append((m.group(1), cells))
    return out


def short(text, n=72):
    text = re.sub(r"`", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= n else text[: n - 1].rstrip() + "…"


def parse_tests():
    text = read(os.path.join(DOCS, "test-notes.md"))
    tests = []
    for line in text.splitlines():
        if not line.startswith("| `TC-"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 10:
            continue
        tid = cells[0].strip("`")
        reqs = re.findall(r"REQ-\d{3}", cells[1])
        ent = re.sub(r"`", "", cells[2])
        area = cells[3]
        pre, steps, exp, typ, prio, plat = cells[4], cells[5], cells[6], cells[7], cells[8], cells[9]
        tests.append({"id": tid, "reqs": reqs, "entities": ent, "area": area, "pre": pre, "steps": steps, "expected": exp, "type": typ, "priority": prio, "platforms": plat})
    return tests


AREA_MAP = {
    "UI": ("screens-and-ui.md", "SYS-012", "ScreenStack / PopupStack / FocusRouter"),
    "Rule engine": ("mechanics.md", "SYS-003", "ResonanceEvaluator"),
    "Crafting": ("mechanics.md", "SYS-004", "CraftingService / ResonanceRingView"),
    "Recovery": ("mechanics.md", "SYS-004 / SYS-009", "CraftingService / SaveService"),
    "Persistence": ("mechanics.md", "SYS-004 / SYS-009", "CraftingService / SaveService"),
    "Input": ("mechanics.md", "SYS-001", "IntentRouter / ListeningLensView"),
    "Excursion": ("mechanics.md", "SYS-007", "ExcursionService / TraceView"),
    "Hints": ("mechanics.md", "SYS-005", "HintService / HintPanel"),
    "Content": ("levels.md", "SYS-002", "ContentRepository / validate_content.py"),
    "Save": ("technical-plan.md", "SYS-009", "SaveService"),
    "Narrative": ("narrative.md", "SYS-008", "StoryService / StoryOverlay"),
    "Animation": ("animation-audio.md", "SYS-012", "SpriteAnimator / ParallaxStage"),
    "Audio": ("animation-audio.md", "SYS-011", "AudioDirector"),
    "A11Y": ("accessibility-localization.md", "SYS-016", "AccessibilitySettings / SettingsService"),
    "Performance": ("technical-plan.md", "SYS-012 / SYS-017", "CameraRig / Profiler"),
    "Assets": ("art-assets.md", "SYS-002", "ArtPipeline / AssetRegister"),
    "Release": ("release-legal.md", "SYS-017 / SYS-018", "BuildPipeline / ReleaseChecklist"),
    "Ethics": ("ethics-audit.md", "SYS-012 / SYS-013", "EthicsAudit / ConsentService"),
    "Analytics": ("analytics-privacy.md", "SYS-013 / SYS-014", "AnalyticsService / ConsentService"),
    "Economy": ("economy.md", "SYS-006", "ProgressionService"),
    "Playtest": ("test-notes.md", "N/A — external protocol", "PlaytestProtocol"),
}



def map_area(area):
    a = area.lower()
    checks = [
        ("rule engine", ("mechanics.md", "SYS-003", "ResonanceEvaluator")),
        ("crafting", ("mechanics.md", "SYS-004", "CraftingService / ResonanceRingView")),
        ("recovery", ("mechanics.md", "SYS-004 / SYS-009", "CraftingService / SaveService")),
        ("persistence", ("mechanics.md", "SYS-004 / SYS-009", "CraftingService / SaveService")),
        ("input", ("mechanics.md", "SYS-001", "IntentRouter / ListeningLensView")),
        ("excursion", ("mechanics.md", "SYS-007", "ExcursionService / TraceView")),
        ("hint", ("mechanics.md", "SYS-005", "HintService / HintPanel")),
        ("core", ("mechanics.md", "SYS-003 / SYS-004", "ResonanceEvaluator / CraftingService")),
        ("content", ("levels.md", "SYS-002", "ContentRepository / validate_content.py")),
        ("save", ("technical-plan.md", "SYS-009", "SaveService")),
        ("narrative", ("narrative.md", "SYS-008", "StoryService / StoryOverlay")),
        ("animation", ("animation-audio.md", "SYS-012", "SpriteAnimator / ParallaxStage")),
        ("audio", ("animation-audio.md", "SYS-011", "AudioDirector")),
        ("a11y", ("accessibility-localization.md", "SYS-016", "AccessibilitySettings / SettingsService")),
        ("accessibility", ("accessibility-localization.md", "SYS-016", "AccessibilitySettings / SettingsService")),
        ("localization", ("accessibility-localization.md", "SYS-015", "LocalizationService / TMP")),
        ("performance", ("technical-plan.md", "SYS-012 / SYS-017", "CameraRig / Profiler")),
        ("asset", ("art-assets.md", "SYS-002", "ArtPipeline / AssetRegister")),
        ("art", ("art-assets.md", "SYS-002", "ArtPipeline / AssetRegister")),
        ("release", ("release-legal.md", "SYS-017 / SYS-018", "BuildPipeline / ReleaseChecklist")),
        ("ethic", ("ethics-audit.md", "SYS-012 / SYS-013", "EthicsAudit / ConsentService")),
        ("analytic", ("analytics-privacy.md", "SYS-013 / SYS-014", "AnalyticsService / ConsentService")),
        ("economy", ("economy.md", "SYS-006", "ProgressionService")),
        ("progression", ("economy.md", "SYS-006", "ProgressionService")),
        ("playtest", ("test-notes.md", "N/A — external protocol", "PlaytestProtocol")),
        ("qa", ("test-notes.md", "N/A — QA process", "TestPlan / SmokeSuite")),
        ("reuse", ("reuse-register.csv", "N/A — tooling", "ReuseAudit / unity-publishing-pipeline")),
        ("business", ("economy.md", "SYS-006 / SYS-013", "ProgressionService / AnalyticsService")),
        ("technical", ("technical-plan.md", "SYS-001..018", "Application / Infrastructure / Presentation")),
        ("ux", ("screens-and-ui.md", "SYS-012", "ScreenStack / PopupStack / FocusRouter")),
        ("ui", ("screens-and-ui.md", "SYS-012", "ScreenStack / PopupStack / FocusRouter")),
    ]
    for needle, val in checks:
        if needle in a:
            return val
    return ("GAME-DESIGN.md", "SYS-012", "Application services")

def build_traceability(tests):
    rows = []
    # Requirement anchor rows
    reqs = table_rows(read(os.path.join(REG, "requirements.md")), r"REQ-\d{3}")
    req_tests = {}
    for t in tests:
        for r in t["reqs"]:
            req_tests.setdefault(r, []).append(t["id"])
    req_files = {}
    for rid, cells in reqs:
        area = cells[2]
        amap = map_area(area)
        req_files[rid] = amap
        linked = req_tests.get(rid, [])
        rows.append(["Requirement", rid, rid, amap[0], amap[1], amap[2], "see linked test entities", ";".join(linked[:4]) + (";…" if len(linked) > 4 else ""),
                     "Specified — runtime execution HOLD", f"registers/requirements.md; {len(linked)} linked tests"])
    # Test rows (every test resolved)
    for t in tests:
        amap = map_area(t["area"])
        rows.append(["Test", t["id"], ";".join(t["reqs"]), amap[0], amap[1], amap[2], short(t["entities"], 160), t["id"],
                     f"Specified — {t['priority']}; runtime HOLD", f"test-notes.md; {t['area']}; {t['type']}"])
    # Content rows
    for path in sorted(glob.glob(os.path.join(DOCS, "data", "requests", "LVL-*.json"))):
        r = json.load(open(path, encoding="utf-8"))
        rows.append(["Content", r["id"], "REQ-007;REQ-001", "levels.md", "SYS-002 / SYS-003 / SYS-004", "ContentRepository / CraftingService",
                     f"{r['id']};{';'.join(r['canonical_solution'])}", "TC-CONT-001;TC-CONT-002;TC-CORE-001", "Specified — data validator PASS; runtime HOLD",
                     f"data/requests/{r['id']}.json; tier={r['tier']}; sample={r['sample']}"])
    # Screen rows
    scr_text = read(os.path.join(DOCS, "screens-and-ui.md"))
    seen = set()
    for sid, cells in table_rows(scr_text, r"SCR-[A-Z]+-\d{2}"):
        if sid in seen:
            continue
        seen.add(sid)
        rows.append(["Screen", sid, "REQ-012", "screens-and-ui.md", "SYS-012", "ScreenStack / PopupStack / FocusRouter", sid, "TC-UI-001", "Specified — runtime HOLD", f"screens-and-ui.md; {short(cells[1], 60)}"])
    # Reward rows
    rm_text = read(os.path.join(DOCS, "reward-map.md"))
    for did, cells in table_rows(rm_text, r"DM-\d{3}"):
        rows.append(["Reward", did, "REQ-014;REQ-023", "reward-map.md", "SYS-011 / SYS-012", "RewardPresenter / AudioDirector", did, "TC-AUD-002;TC-AUD-003;TC-ANM-002", "Specified — runtime HOLD", f"reward-map.md; {short(cells[1], 60)}"])
    # Ethic rows
    for eid, cells in table_rows(read(os.path.join(DOCS, "ethics-audit.md")), r"ETH-\d{3}"):
        rows.append(["EthicsAudit", eid, "REQ-023", "ethics-audit.md", "SYS-012 / SYS-013", "EthicsAudit", eid, "TC-ETH-001", "PASS (design) — RC re-audit HOLD", f"ethics-audit.md; {cells[2]}"])
    # Unlock rows
    for uid, cells in table_rows(read(os.path.join(DOCS, "economy.md")), r"UNL-\d{3}"):
        rows.append(["Unlock", uid, "REQ-011", "economy.md", "SYS-006", "ProgressionService", uid, "TC-ECO-003", "Specified — runtime HOLD", f"economy.md; {short(cells[1], 60)}"])
    # Asset/audio rows (family anchors; full IDs in id-registry)
    rows.append(["AssetFamily", "AST-* (231)", "REQ-013;REQ-024", "art-assets.md", "SYS-002", "ArtPipeline", "data/asset-register.csv", "TC-ASSET-001;TC-ASSET-002;TC-ASSET-003", "Specified — prompt coverage PASS; candidate review HOLD", "asset-engine.md §1, §5; data/asset-register.csv"])
    rows.append(["AudioFamily", "SFX-* (60/101) + MUS-* (15)", "REQ-015;REQ-024", "animation-audio.md", "SYS-011", "AudioDirector", "animation-audio.md §4–5", "TC-AUD-001;TC-AUD-002;TC-AUD-008", "Specified — prompt coverage PASS; audio production/QA HOLD", "asset-engine.md §3–4"])
    rows.append(["AnimationFamily", "ANM-* (157)", "REQ-014;REQ-024", "animation-audio.md", "SYS-012", "SpriteAnimator / ParallaxStage", "animation-audio.md §2", "TC-ANM-001;TC-ANM-002", "Specified — prompt coverage PASS; runtime HOLD", "asset-engine.md §2, §6"])
    return rows


def write_traceability(rows):
    path = os.path.join(REG, "traceability.csv")
    header = ["entity_type", "entity_id", "requirement_id", "design_id", "system_id", "component_id", "asset_or_data_id", "test_id", "status", "evidence"]
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    return len(rows)


def build_id_registry(tests):
    L = []
    A = L.append
    A("# ID Registry — Potion Merchant")
    A("")
    A("Version 1.0.0 · Every entity ID used in the package, its owning file and status. Generated by `tools/build_registry.py`; validation re-checks register coverage. IDs must stay identical everywhere; changing an ID requires updating every occurrence and re-running `tools/validate_package.py`.")
    A("")
    A("## 1. Control, requirements and registers")
    A("")
    A("| ID | Name / summary | Owning file | Status |")
    A("|---|---|---|---|")
    for rid, cells in table_rows(read(os.path.join(REG, "requirements.md")), r"REQ-\d{3}"):
        A(f"| `{rid}` | {short(cells[1], 90)} | requirements.md | {short(cells[-1], 60)} |")
    for aid, cells in table_rows(read(os.path.join(REG, "assumptions.md")), r"ASM-\d{3}"):
        A(f"| `{aid}` | {short(cells[1], 90)} | assumptions.md | Open — assumed |")
    for did, cells in table_rows(read(os.path.join(REG, "decision-log.md")), r"DEC-\d{3}"):
        A(f"| `{did}` | {short(cells[2], 90)} | decision-log.md | Decided 2026-12-30 |")
    for oid, cells in table_rows(read(os.path.join(REG, "open-questions.md")), r"OQ-\d{3}"):
        A(f"| `{oid}` | {short(cells[1], 90)} | open-questions.md | {short(cells[-1], 40)} |")
    for kid, cells in table_rows(read(os.path.join(REG, "risk-register.md")), r"RSK-\d{3}"):
        A(f"| `{kid}` | {short(cells[1], 90)} | risk-register.md | Open — mitigation active |")
    for pid, cells in table_rows(read(os.path.join(REG, "policy-register.md")), r"POL-\d{3}"):
        A(f"| `{pid}` | {short(cells[1] + ' — ' + cells[2], 90)} | policy-register.md | Recorded; live re-check HOLD |")
    for eid, cells in table_rows(read(os.path.join(DOCS, "ethics-audit.md")), r"ETH-\d{3}"):
        A(f"| `{eid}` | {short(cells[2] + ' — ' + cells[1], 90)} | ethics-audit.md | PASS (design); RC re-audit HOLD |")
    for dmid, cells in table_rows(read(os.path.join(DOCS, "reward-map.md")), r"DM-\d{3}"):
        A(f"| `{dmid}` | {short(cells[1], 90)} | reward-map.md | Specified |")
    A("")
    A("## 2. Mechanics, controls, objects, screens, states and quality entities")
    A("")
    A("| ID | Name / summary | Owning file | Status |")
    A("|---|---|---|---|")
    mech = read(os.path.join(DOCS, "mechanics.md"))
    for mid, cells in table_rows(mech, r"MECH-\d{3}"):
        A(f"| `{mid}` | {short(cells[1], 90)} | mechanics.md | Specified |")
    for cid, cells in table_rows(mech, r"CTRL-\d{2}"):
        A(f"| `{cid}` | {short(cells[1], 90)} | mechanics.md | Specified |")
    for oid, cells in table_rows(mech, r"OBJ-\d{3}"):
        A(f"| `{oid}` | {short(cells[1], 90)} | mechanics.md | Specified |")
    for sid, cells in table_rows(mech, r"SYS-\d{2}"):
        A(f"| `{sid}` | Flow state: {short(cells[1], 80)} | mechanics.md | Specified |")
    for sid, cells in table_rows(read(os.path.join(DOCS, "technical-plan.md")), r"SYS-\d{3}"):
        A(f"| `{sid}` | System: {short(cells[0].replace('`', ''), 0)}{short(cells[1], 85)} | technical-plan.md | Specified |")
    scr_seen = set()
    for sid, cells in table_rows(read(os.path.join(DOCS, "screens-and-ui.md")), r"SCR-[A-Z]+-\d{2}"):
        if sid in scr_seen:
            continue
        scr_seen.add(sid)
        A(f"| `{sid}` | {short(cells[1], 90)} | screens-and-ui.md | Specified |")
    for aid, cells in table_rows(read(os.path.join(DOCS, "accessibility-localization.md")), r"A11Y-\d{2}"):
        A(f"| `{aid}` | {short(cells[1] + ' — ' + cells[2], 90)} | accessibility-localization.md | Specified |")
    for nid, cells in table_rows(read(os.path.join(DOCS, "analytics-privacy.md")), r"ANL-\d{3}"):
        A(f"| `{nid}` | `{cells[1].strip('`')}` — {short(cells[3], 70)} | analytics-privacy.md | Specified |")
    for kid, cells in table_rows(read(os.path.join(DOCS, "analytics-privacy.md")), r"KPI-\d{2}"):
        A(f"| `{kid}` | {short(cells[1], 90)} | analytics-privacy.md | `ASM` target |")
    A("")
    A("## 3. Content, story, progression and collectibles")
    A("")
    A("| ID | Name / summary | Owning file | Status |")
    A("|---|---|---|---|")
    sites_doc = json.load(open(os.path.join(DOCS, "data", "sites.json"), encoding="utf-8"))
    for chp in sites_doc["chapters"]:
        A(f"| `{chp['id']}` | Chapter: {short(chp['name'], 80)} | levels.md / narrative.md | Specified |")
    for st in sites_doc["sites"]:
        A(f"| `{st['id']}` | {short(st['name'] + ' (' + st['kind'] + ', ' + st['chapter'] + ')', 85)} | levels.md / data/sites.json | Specified |")
    for lid, cells in table_rows(read(os.path.join(DOCS, "levels.md")), r"LVL-[0-9A-Z]+-\d{2}"):
        A(f"| `{lid}` | {short(cells[1], 85)} | levels.md / data/requests | Specified |")
    for iid, cells in table_rows(read(os.path.join(DOCS, "levels.md")), r"ING-\d{3}"):
        A(f"| `{iid}` | {short(cells[1] + ' (' + cells[2] + ', ' + cells[3] + ')', 85)} | levels.md / data/ingredients.json | Specified |")
    for sid, cells in table_rows(read(os.path.join(DOCS, "levels.md")), r"SHARD-\d{2}"):
        A(f"| `{sid}` | {short(cells[1] + ' — ' + cells[2], 85)} | levels.md | Specified |")
    for chid, cells in table_rows(read(os.path.join(DOCS, "narrative.md")), r"CH-\d{2}"):
        A(f"| `{chid}` | {short(cells[1] + ' — ' + cells[2], 85)} | narrative.md | Specified |")
    for stid, cells in table_rows(read(os.path.join(DOCS, "narrative.md")), r"STB-\d{3}"):
        A(f"| `{stid}` | {short(cells[2] + ' — ' + cells[3], 85)} | narrative.md | Specified |")
    for uid, cells in table_rows(read(os.path.join(DOCS, "economy.md")), r"UNL-\d{3}"):
        A(f"| `{uid}` | {short(cells[1], 85)} | economy.md | Specified |")
    for rid, cells in table_rows(read(os.path.join(DOCS, "economy.md")), r"RES-\d{2}"):
        A(f"| `{rid}` | {short(cells[1] + ' — ' + cells[2], 85)} | economy.md | Specified |")
    A("")
    A("## 4. Asset, animation and audio IDs")
    A("")
    A("| ID | Name / summary | Owning file | Status |")
    A("|---|---|---|---|")
    for a in S.ENV + S.CHARS + S.INGREDIENTS_ASSETS + S.OBJECTS + S.VFX_ASSETS + S.UI + S.STORE:
        A(f"| `{a['id']}` | {short(a['name'], 75)} ({a['category']}) | data/asset-register.csv; asset-engine.md | Specified — generated candidate, review HOLD |")
    for f in S.FONTS:
        A(f"| `{f['id']}` | {short(f['name'], 75)} | asset-engine.md §6 | Source only |")
    for cap in S.CAPTURES:
        A(f"| `{cap['id']}` | {short(cap['name'], 75)} | asset-engine.md §6 | Source only — capture at beta |")
    for a in S.ANIMS:
        kind = "generated sheet" if a["sheet"] else "procedural"
        A(f"| `{a['id']}` | {short(a['target'] + ' — ' + a['trigger'], 75)} | animation-audio.md; asset-engine.md | Specified — {kind} |")
    for row in S.sfx_variant_rows():
        b = row["base"]
        A(f"| `{row['file_id']}` | {short(b['name'] + f' (variant {row[chr(118)+chr(97)+chr(114)+chr(105)+chr(97)+chr(110)+chr(116)]} of {b[chr(118)+chr(97)+chr(114)+chr(105)+chr(97)+chr(110)+chr(116)+chr(115)]})', 75)} | asset-engine.md §3 | Specified — candidate |")
    for m in S.MUSIC:
        A(f"| `{m['id']}` | {short(m['name'] + ' — ' + m['when'], 75)} | asset-engine.md §4 | Specified — candidate |")
    for h in S.HAPTICS:
        A(f"| `{h['id']}` | {short(h['event'], 75)} | animation-audio.md §6.1 | Source only — platform haptic |")
    A("")
    A("## 5. Test cases")
    A("")
    A("| ID | Area / name | Linked requirements | Priority | Status |")
    A("|---|---|---|---|---|")
    for t in tests:
        A(f"| `{t['id']}` | {short(t['area'] + ' — ' + t['entities'], 85)} | {', '.join(t['reqs'])} | {t['priority']} | Specified — runtime HOLD |")
    A("")
    A("## 6. Summary counts")
    A("")
    A("| Family | Count |")
    A("|---|---|")
    A(f"| Requirements (`REQ`) | {len(table_rows(read(os.path.join(REG, 'requirements.md')), r'REQ-\\d{{3}}'))} |")
    A(f"| Assumptions (`ASM`) | {len(table_rows(read(os.path.join(REG, 'assumptions.md')), r'ASM-\\d{{3}}'))} |")
    A(f"| Decisions (`DEC`) | {len(table_rows(read(os.path.join(REG, 'decision-log.md')), r'DEC-\\d{{3}}'))} |")
    A(f"| Open questions (`OQ`) | {len(table_rows(read(os.path.join(REG, 'open-questions.md')), r'OQ-\\d{{3}}'))} |")
    A(f"| Risks (`RSK`) | {len(table_rows(read(os.path.join(REG, 'risk-register.md')), r'RSK-\\d{{3}}'))} |")
    A(f"| Policies (`POL`) | {len(table_rows(read(os.path.join(REG, 'policy-register.md')), r'POL-\\d{{3}}'))} |")
    A(f"| Ethics rows (`ETH`) | {len(table_rows(read(os.path.join(DOCS, 'ethics-audit.md')), r'ETH-\\d{{3}}'))} |")
    A(f"| Rewards (`DM`) | {len(table_rows(read(os.path.join(DOCS, 'reward-map.md')), r'DM-\\d{{3}}'))} |")
    A(f"| Test cases (`TC`) | {len(tests)} |")
    A(f"| Content units (`LVL`) | {len(glob.glob(os.path.join(DOCS, 'data', 'requests', 'LVL-*.json')))} |")
    A(f"| Ingredients (`ING`) | {len(S.content_spec.INGREDIENTS)} |")
    c = S.counts()
    A(f"| Visual AST IDs | {c['visual_nonstore'] + c['store']} |")
    A(f"| Animation IDs (`ANM`) | {c['anims']} |")
    A(f"| SFX base IDs / variant files | {c['sfx_bases']} / {c['sfx_variants']} |")
    A(f"| Music cues (`MUS`) | {c['music']} |")
    A(f"| Haptic patterns (`HAP`) | {c['haptics']} |")
    A("")
    with open(os.path.join(REG, "id-registry.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L) + "\n")
    return len(L)


def main():
    tests = parse_tests()
    rows = build_traceability(tests)
    tr = write_traceability(rows)
    lines = build_id_registry(tests)
    print(f"wrote traceability.csv ({tr} rows) and id-registry.md ({lines} lines); tests parsed: {len(tests)}")


if __name__ == "__main__":
    main()
