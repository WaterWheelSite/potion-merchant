#!/usr/bin/env python3
"""Validate the Potion Merchant Standard design package: files, registers, data, ID references and prompt coverage."""
import csv
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOCS = os.path.join(ROOT, ".docs", "gameplan")
sys.path.insert(0, HERE)
import asset_specs as S  # noqa: E402
import validate_content  # noqa: E402

errors = []
warnings = []
info = []


def err(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


REQUIRED = [
    "GAME-DESIGN.md", "PROGRESS.md", "profile.md", "module-activation.md", "deliverable-manifest.md", "reuse-register.csv",
    "mechanics.md", "reward-map.md", "ethics-audit.md", "levels.md", "narrative.md", "economy.md", "screens-and-ui.md",
    "art-assets.md", "animation-audio.md", "technical-plan.md", "accessibility-localization.md", "test-notes.md",
    "release-legal.md", "analytics-privacy.md", "asset-engine.md",
    "registers/requirements.md", "registers/id-registry.md", "registers/assumptions.md", "registers/decision-log.md",
    "registers/open-questions.md", "registers/risk-register.md", "registers/policy-register.md", "registers/traceability.csv",
    "data/asset-register.csv", "data/ingredients.json", "data/sites.json", "data/spec-manifest.json",
]
NA_ABSENT = ["simulation.md", "ai-procedural.md", "monetization.md", "retention.md"]

# 1. Deliverables
for rel in REQUIRED:
    if not os.path.isfile(os.path.join(DOCS, rel)):
        err(f"missing required deliverable: {rel}")
for rel in NA_ABSENT:
    if os.path.exists(os.path.join(DOCS, rel)):
        err(f"N/A deliverable should not exist: {rel}")
info.append(f"deliverables expected: {len(REQUIRED)} present/expected, {len(NA_ABSENT)} N/A files absent")

# 2. Content data
content_errors, requests, ingredients, samples = validate_content.validate()
for e in content_errors:
    err("content: " + e)
if len(requests) != 16:
    err(f"expected 16 requests, found {len(requests)}")
if len(samples) != 8:
    err(f"expected 8 samples, found {len(samples)}")
info.append(f"content data: {len(requests)} requests, {len(ingredients)} ingredients, {len(samples)} full samples")

# 3. Tests & requirements
tests_text = read(os.path.join(DOCS, "test-notes.md"))
tests = {}
for line in tests_text.splitlines():
    if line.startswith("| `TC-"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 10:
            continue
        tid = cells[0].strip("`")
        if tid in tests:
            err(f"duplicate test id {tid}")
        tests[tid] = {"reqs": re.findall(r"REQ-\d{3}", cells[1]), "area": cells[3]}
req_text = read(os.path.join(DOCS, "registers", "requirements.md"))
reqs = {}
for line in req_text.splitlines():
    if line.startswith("| `REQ-"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        rid = cells[0].strip("`")
        cell = cells[7].replace("`", "")
        expanded = []
        for m in re.finditer(r"TC-([A-Z0-9]+)-(\d{3})(?:\s*[–-]\s*(\d{3}))?", cell):
            pre, a, b = m.group(1), int(m.group(2)), m.group(3)
            if b:
                for n in range(a, int(b) + 1):
                    expanded.append(f"TC-{pre}-{n:03d}")
            else:
                expanded.append(f"TC-{pre}-{a:03d}")
        reqs[rid] = {"priority": cells[3], "tests": sorted(set(expanded))}
if len(reqs) != 28:
    err(f"expected 28 requirements, found {len(reqs)}")
if len(tests) != 141:
    warn(f"expected 141 tests, found {len(tests)}")
for rid, r in reqs.items():
    if not r["tests"]:
        err(f"requirement without linked tests: {rid}")
    for tid in r["tests"]:
        if tid not in tests:
            err(f"{rid} links unknown test {tid}")
for tid, t in tests.items():
    if not t["reqs"]:
        err(f"test without requirement: {tid}")
    for rid in t["reqs"]:
        if rid not in reqs:
            err(f"{tid} links unknown requirement {rid}")
    else:
        # every test should be linked back from at least one requirement
        if not any(tid in reqs.get(rid, {}).get("tests", []) for rid in t["reqs"]):
            warn(f"{tid} is not listed in its requirement's Test IDs cell")
for rid in reqs:
    if rid not in tests_text:
        err(f"requirements.md {rid} not mentioned in test-notes.md")
info.append(f"requirements: {len(reqs)}; tests: {len(tests)}; tests with requirement links: {sum(1 for t in tests.values() if t['reqs'])}")

# 4. Traceability
trace_path = os.path.join(DOCS, "registers", "traceability.csv")
trace_rows = list(csv.reader(open(trace_path, encoding="utf-8")))
expected_header = ["entity_type", "entity_id", "requirement_id", "design_id", "system_id", "component_id", "asset_or_data_id", "test_id", "status", "evidence"]
if not trace_rows or trace_rows[0] != expected_header:
    err("traceability.csv header does not match template")
tr = trace_rows[1:]
tr_reqs = {r[2].split(";")[0].strip() for r in tr if r and r[0] == "Requirement"}
for rid in reqs:
    if rid not in tr_reqs:
        err(f"traceability missing requirement anchor {rid}")
tr_test_ids = set()
for r in tr:
    if r and r[0] == "Test":
        tr_test_ids.add(r[1])
for tid in tests:
    if tid not in tr_test_ids:
        err(f"traceability missing test row {tid}")
for r in tr:
    if r and r[0] == "Requirement" and not r[3]:
        err(f"traceability requirement row {r[1]} missing design_id")
info.append(f"traceability rows: {len(tr)} (Requirement {sum(1 for r in tr if r[0] == 'Requirement')}, Test {sum(1 for r in tr if r[0] == 'Test')})")

# 5. Asset engine & manifest
manifest = json.load(open(os.path.join(DOCS, "data", "spec-manifest.json"), encoding="utf-8"))
ae = read(os.path.join(DOCS, "asset-engine.md"))
sections = re.split(r"^## ", ae, flags=re.M)
sec_rows = {}
for sec in sections:
    title = sec.splitlines()[0] if sec.splitlines() else ""
    m = re.match(r"(\d+)\.", title)
    if not m:
        continue
    num = int(m.group(1))
    sec_rows[num] = [ln for ln in sec.splitlines() if ln.startswith("| `")]
c = manifest["counts"]
expected_counts = {1: c["visual_nonstore"], 2: c["sheets"], 3: c["sfx_variants"], 4: c["music"], 5: c["store"], 6: c["source_only"]}
for num, exp in expected_counts.items():
    got = len(sec_rows.get(num, []))
    if got != exp:
        err(f"asset-engine section {num}: expected {exp} rows, found {got}")
total_generated = sum(len(sec_rows.get(n, [])) for n in (1, 2, 3, 4, 5))
if total_generated != c["total_generated"]:
    err(f"asset-engine generated rows total {total_generated}, expected {c['total_generated']}")

def ids_of(sec):
    out = []
    for ln in sec_rows.get(sec, []):
        m = re.match(r"\| `([^`]+)`", ln)
        if m:
            out.append(m.group(1))
    return out

expect_sets = {
    1: set(manifest["visual_nonstore_ids"]),
    2: set(manifest["sheet_ids"]),
    3: set(manifest["sfx_variant_ids"]),
    4: set(manifest["music_ids"]),
    5: set(manifest["store_ids"]),
    6: set(manifest["font_ids"] + manifest["haptic_ids"] + manifest["procedural_anim_ids"] + manifest["capture_ids"]),
}
for sec, exp_set in expect_sets.items():
    got = ids_of(sec)
    if len(got) != len(set(got)):
        err(f"asset-engine section {sec} has duplicate IDs")
    missing = exp_set - set(got)
    extra = set(got) - exp_set
    if missing:
        err(f"asset-engine section {sec} missing IDs: {sorted(missing)[:8]}")
    if extra:
        err(f"asset-engine section {sec} has unexpected IDs: {sorted(extra)[:8]}")

needles = [
    f"| Total generated outputs | {c['total_generated']} |", f"| Visual assets (non-store AST) | {c['visual_nonstore']} |",
    f"| Store and launch generated assets | {c['store']} |", f"| Animation sheets / VFX flipbooks | {c['sheets']} |",
    f"| Audio SFX variant files | {c['sfx_variants']} |", f"| Music tracks and stems | {c['music']} |",
    f"| Source-only / non-generated assets | {c['source_only']} |", "| Missing assets (must be 0) | 0 |", "| Prompt check failures (must be 0) | 0 |",
    "**Coverage result: PASS — zero missing prompts.**",
]
for needle in needles:
    if needle not in ae:
        err(f"asset-engine summary missing: {needle}")
if re.search(r"^\| `TEMP-ASSET-", ae, flags=re.M):
    err("asset-engine contains a TEMP-ASSET prompt row")
info.append(f"asset-engine generated rows: {total_generated}; source-only rows: {len(sec_rows.get(6, []))}")

# 6. Asset register contract
reg_path = os.path.join(DOCS, "data", "asset-register.csv")
reg_rows = list(csv.DictReader(open(reg_path, encoding="utf-8")))
reg_cols = ["asset_id", "name", "category", "purpose", "dimension", "representation", "format", "size", "pivot", "import_settings", "variants",
            "licence", "source", "generation_prompt", "acceptance_check", "mesh", "rig", "lod", "collision", "materials_or_textures",
            "slicing_or_atlas", "sorting_or_occlusion", "status"]
if list(reg_rows[0].keys()) != reg_cols:
    err("asset-register.csv header does not match template columns")
if len(reg_rows) != c["visual_nonstore"] + c["store"]:
    err(f"asset-register expected {c['visual_nonstore'] + c['store']} rows, found {len(reg_rows)}")
reg_ids = [r["asset_id"] for r in reg_rows]
if len(reg_ids) != len(set(reg_ids)):
    err("asset-register has duplicate asset_id values")
for r in reg_rows:
    for col in reg_cols:
        if col != "generation_prompt" and not str(r.get(col, "")).strip():
            err(f"asset-register {r.get('asset_id')} empty field {col}")
    if "TEMP-ASSET" in r["asset_id"]:
        err(f"TEMP-ASSET row in asset register: {r['asset_id']}")
if set(reg_ids) != set(manifest["visual_nonstore_ids"] + manifest["store_ids"]):
    err("asset-register IDs do not match spec manifest AST IDs")
info.append(f"asset-register rows: {len(reg_rows)}")

# 7. Cross-document ID references
md_files = []
for base, _dirs, names in os.walk(DOCS):
    for n in sorted(names):
        if n.endswith(".md") or n.endswith(".csv"):
            md_files.append(os.path.join(base, n))
for extra in ("README.md",):
    p = os.path.join(ROOT, extra)
    if os.path.isfile(p):
        md_files.append(p)
blob = "\n".join(read(p) for p in md_files if not p.replace("\\", "/").endswith("registers/id-registry.md"))

# 7a. core ID families
def check_refs(prefix, known, pattern=None, base_prefix=False):
    rx = re.compile(pattern or (r"\b" + prefix + r"-[A-Z0-9]+(?:-[A-Z0-9]+)*\b"))
    seen = {}
    for m in rx.finditer(blob):
        tok = m.group(0)
        if "..." in tok or tok.endswith("-"):
            continue
        nxt = blob[m.end():m.end() + 1]
        if nxt in ("*", "{"):
            continue
        ok = tok in known
        if not ok and base_prefix:
            ok = any(k.startswith(tok + "-") for k in known)
        if not ok:
            seen[tok] = seen.get(tok, 0) + 1
    for tok, cnt in sorted(seen.items()):
        err(f"unknown {prefix} ID referenced ({cnt}x): {tok}")

check_refs("REQ", set(reqs), r"\bREQ-\d{3}\b")
check_refs("TC", set(tests), r"\bTC-[A-Z0-9]+-\d{3}\b")
narr = read(os.path.join(DOCS, "narrative.md"))
stb_ids = set(re.findall(r"^\| `(STB-\d{3})`", narr, flags=re.M))
ch_ids = set(re.findall(r"^\| `(CH-\d{2})`", narr, flags=re.M))
if len(stb_ids) != 40:
    err(f"expected 40 STB beats, found {len(stb_ids)}")
if len(ch_ids) != 11:
    err(f"expected 11 cast entries, found {len(ch_ids)}")
for req in requests:
    for k in ("intro_beat", "outro_beat"):
        pass
    for bid in [req["story_beats"]["intro"], req["story_beats"]["outro"]]:
        if bid not in stb_ids:
            err(f"{req['id']} references unknown story beat {bid}")
    if req["client"] not in ch_ids and req["client"] not in ("OBJ-008", "OBJ-012"):
        err(f"{req['id']} references unknown client {req['client']}")
    if req["music"] not in set(manifest["music_ids"]):
        err(f"{req['id']} references unknown music {req['music']}")

check_refs("STB", stb_ids, r"\bSTB-\d{3}\b")
check_refs("CH", ch_ids, r"\bCH-\d{2}\b")
lvl_ids = set(r["id"] for r in requests)
check_refs("LVL", lvl_ids, r"\bLVL-(?:0[1-4]|EX)-\d{2}\b")
ing_ids = set(i["id"] for i in ingredients)
check_refs("ING", ing_ids, r"\bING-\d{3}\b")
scr_text = read(os.path.join(DOCS, "screens-and-ui.md"))
scr_ids = set(re.findall(r"^\| `(SCR-[A-Z]+-\d{2})`", scr_text, flags=re.M))
if len(scr_ids) != 27:
    err(f"expected 27 active screens, found {len(scr_ids)}")
scr_headings = re.findall(r"^### 7\.\d+ `(SCR-[A-Z]+-\d{2})`", scr_text, flags=re.M)
for sid in scr_headings:
    if sid not in scr_ids:
        err(f"screen heading {sid} not in inventory")
if len(scr_headings) != 27:
    err(f"expected 27 screen specification blocks, found {len(scr_headings)}")
check_refs("SCR", scr_ids, r"\bSCR-[A-Z]+-\d{2}\b")
anim_ids = set(manifest["anim_ids"])
check_refs("ANM", anim_ids, r"\bANM-[A-Z]+-\d{3}\b")
sfx_ids = set(manifest["sfx_base_ids"]) | set(manifest["sfx_variant_ids"])
check_refs("SFX", sfx_ids, r"\bSFX-[A-Z]+-\d{3}(?:-v\d+)?\b")
check_refs("MUS", set(manifest["music_ids"]), r"\bMUS-\d{3}\b")
check_refs("HAP", set(manifest["haptic_ids"]), r"\bHAP-\d{3}\b")
ast_ids = set(manifest["ast_ids"]) | set(manifest["font_ids"]) | set(manifest["capture_ids"])
check_refs("AST", ast_ids, base_prefix=True)
# Other families defined in registers/docs
for prefix, owner_file, pat in [
    ("SHARD", os.path.join(DOCS, "levels.md"), r"\bSHARD-\d{2}\b"),
    ("UNL", os.path.join(DOCS, "economy.md"), r"\bUNL-\d{3}\b"),
    ("RES", os.path.join(DOCS, "economy.md"), r"\bRES-\d{2}\b"),
    ("A11Y", os.path.join(DOCS, "accessibility-localization.md"), r"\bA11Y-\d{2}\b"),
    ("ANL", os.path.join(DOCS, "analytics-privacy.md"), r"\bANL-\d{3}\b"),
    ("KPI", os.path.join(DOCS, "analytics-privacy.md"), r"\bKPI-\d{2}\b"),
    ("DM", os.path.join(DOCS, "reward-map.md"), r"\bDM-\d{3}\b"),
    ("ETH", os.path.join(DOCS, "ethics-audit.md"), r"\bETH-\d{3}\b"),
    ("RSK", os.path.join(DOCS, "registers", "risk-register.md"), r"\bRSK-\d{3}\b"),
    ("POL", os.path.join(DOCS, "registers", "policy-register.md"), r"\bPOL-\d{3}\b"),
    ("ASM", os.path.join(DOCS, "registers", "assumptions.md"), r"\bASM-\d{3}\b"),
    ("DEC", os.path.join(DOCS, "registers", "decision-log.md"), r"\bDEC-\d{3}\b"),
    ("OQ", os.path.join(DOCS, "registers", "open-questions.md"), r"\bOQ-\d{3}\b"),
]:
    known = set(re.findall(r"`(" + prefix + r"-\d+)`", read(owner_file)))
    check_refs(prefix, known, pat)

# 7b. narrative line limits
for line in narr.splitlines():
    if not line.startswith("| `STB-"):
        continue
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) < 7:
        err(f"narrative row malformed: {cells[0]}")
        continue
    bid = cells[0].strip("`")
    exact = cells[3]
    parts = [p.strip() for p in exact.split("<br>")]
    if len(parts) != 2:
        err(f"{bid}: expected exactly 2 lines, found {len(parts)}")
    for k, p in enumerate(parts):
        if len(p) > 78:
            err(f"{bid} line {k+1} length {len(p)} > 78: {p}")
    if cells[4].strip() != "Yes":
        err(f"{bid}: Skippable must be Yes")

# 7c. forbidden placeholders / wording in docs
for p in md_files:
    rel = os.path.relpath(p, DOCS).replace("\\", "/")
    text = read(p)
    if re.search(r"\bTBD\b", text) or re.search(r"\bTODO\b", text):
        err(f"{rel}: contains TBD/TODO")
    if re.search(r"\betc\.", text, flags=re.I):
        err(f"{rel}: uses 'etc.'")
    if re.search(r"\band so on\b", text, flags=re.I):
        err(f"{rel}: uses 'and so on'")
    if re.search(r"\bREQ_\d", text):
        err(f"{rel}: REQ_ typo present")

# 8. Registers coverage
counts_expected = [
    (os.path.join(DOCS, "registers", "assumptions.md"), r"`(ASM-\d{3})`", 24, "ASM"),
    (os.path.join(DOCS, "registers", "decision-log.md"), r"`(DEC-\d{3})`", 18, "DEC"),
    (os.path.join(DOCS, "registers", "open-questions.md"), r"`(OQ-\d{3})`", 8, "OQ"),
    (os.path.join(DOCS, "registers", "risk-register.md"), r"`(RSK-\d{3})`", 16, "RSK"),
    (os.path.join(DOCS, "registers", "policy-register.md"), r"`(POL-\d{3})`", 11, "POL"),
    (os.path.join(DOCS, "ethics-audit.md"), r"`(ETH-\d{3})`", 56, "ETH"),
    (os.path.join(DOCS, "reward-map.md"), r"`(DM-\d{3})`", 18, "DM"),
]
for path, pattern, exp, name in counts_expected:
    ids = set(re.findall(pattern, read(path)))
    if len(ids) != exp:
        warn(f"{name}: expected {exp} unique IDs, found {len(ids)}")
    info.append(f"{name} IDs defined: {len(ids)}")

eth = read(os.path.join(DOCS, "ethics-audit.md"))
eth_rows = [ln for ln in eth.splitlines() if ln.startswith("| `ETH-")]
if len(eth_rows) != 56:
    err(f"ethics audit expected 56 rows, found {len(eth_rows)}")
for q in [f"EQ-{i:02d}" for i in range(1, 22)]:
    if f"`{q}`" not in eth:
        err(f"ethics audit missing {q}")
    if not any(f"`{q}`" in ln for ln in eth_rows):
        err(f"ethics audit has no row for {q}")
if "| FIX |" in eth:
    err("ethics audit has an open FIX row")

pol = read(os.path.join(DOCS, "registers", "policy-register.md"))
pol_rows = [ln for ln in pol.splitlines() if ln.startswith("| `POL-")]
if len(pol_rows) != 11:
    err(f"policy register expected 11 rows, found {len(pol_rows)}")
for ln in pol_rows:
    if "http" not in ln:
        err("policy row without URL: " + ln[:60])

# 9. ID registry coverage for core families
idreg = read(os.path.join(DOCS, "registers", "id-registry.md"))
for fam, ids in [("REQ", reqs.keys()), ("TC", tests.keys()), ("STB", stb_ids), ("CH", ch_ids), ("LVL", lvl_ids), ("ING", ing_ids),
                 ("AST", ast_ids), ("SCR", scr_ids), ("ANM", anim_ids), ("MUS", manifest["music_ids"]), ("HAP", manifest["haptic_ids"])]:
    miss = [x for x in ids if f"`{x}`" not in idreg]
    if miss:
        err(f"id-registry missing {len(miss)} {fam} IDs, e.g. {sorted(miss)[:5]}")
for pre in ("ASM-001", "DEC-001", "OQ-001", "RSK-001", "POL-001", "ETH-001", "DM-001", "UNL-001", "RES-01", "A11Y-01", "ANL-001"):
    if f"`{pre}`" not in idreg:
        err(f"id-registry missing {pre}")

# 10. Manifest / GAME-DESIGN presence checks (if present)
man_path = os.path.join(DOCS, "deliverable-manifest.md")
if os.path.isfile(man_path):
    man = read(man_path)
    if "N/A —" not in man:
        err("deliverable-manifest.md has no N/A rationale")
    for rel in ["mechanics.md", "asset-engine.md", "analytics-privacy.md"]:
        if rel not in man:
            err(f"deliverable-manifest missing mention of {rel}")
gd_path = os.path.join(DOCS, "GAME-DESIGN.md")
if os.path.isfile(gd_path):
    gd = read(gd_path)
    for needle in ["Document control", "Game Profile", "Module Activation", "Narrative", "Level", "Economy", "Screens", "Art", "Animation", "Technical", "Accessibility", "Analytics", "QA", "Release", "Ethics", "Self-check"]:
        if needle.lower() not in gd.lower():
            err(f"GAME-DESIGN.md missing section/topic: {needle}")
    for needle in [f"360", "157", "231", "56", "141"]:
        if needle not in gd:
            warn(f"GAME-DESIGN.md does not mention count {needle}")

# Print summary
print("Potion Merchant package validation")
print("=" * 38)
for line in info:
    print("INFO:", line)
for w in warnings:
    print("WARN:", w)
if errors:
    print(f"\nFAIL - {len(errors)} error(s):")
    for e in errors:
        print("  -", e)
    sys.exit(1)
print(f"\nPASS - 0 errors, {len(warnings)} warning(s).")
print("Scope: design package, registers, content data, asset/prompt coverage and ID links. Unity runtime tests, playtests, legal/policy sign-off and release remain HOLD.")
