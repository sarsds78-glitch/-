#!/usr/bin/env python3
"""Library validator — checks catalogue integrity, pilot files, test-record honesty.

Run:  python3 tools/validators/validate_library.py
Exit 0 = VALIDATION PASSED, exit 1 = failures listed.
No third-party dependencies (stdlib only).
"""
import csv
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
errors = []

def err(msg):
    errors.append(msg)

# 1) Catalogue: 1100 rows, unique ids, known statuses
cat_path = os.path.join(ROOT, "docs/catalogue/skills-catalogue.csv")
if not os.path.exists(cat_path):
    err("MISSING docs/catalogue/skills-catalogue.csv")
    rows = []
else:
    with open(cat_path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

if len(rows) != 1100:
    err(f"catalogue rows = {len(rows)}, expected 1100")

ids = [r["id"] for r in rows]
if len(set(ids)) != len(ids):
    dupes = sorted({i for i in ids if ids.count(i) > 1})
    err(f"duplicate ids: {dupes[:10]}")
if not all(re.fullmatch(r"MG-[A-Z0-9]+-\d{3}", i) for i in ids):
    err("some ids do not match MG-<PREFIX>-NNN")

ALLOWED_STATUS = {"planned", "draft", "in-review", "verified", "deprecated"}
ALLOWED_PLATFORM = {"platform-independent", "android", "desktop-windows-macos-required"}

# 2) Per-row + pilot file checks
for r in rows:
    if r["status"] not in ALLOWED_STATUS:
        err(f"{r['id']}: bad status {r['status']!r}")
    if r["platform"] not in ALLOWED_PLATFORM:
        err(f"{r['id']}: bad platform {r['platform']!r}")
    if r["status"] == "verified" and not r["tested_on"].strip():
        err(f"{r['id']}: marked verified without tested_on (dishonest status)")
    if r["status"] != "planned":
        p = os.path.join(ROOT, r["path"]) if r["path"] else ""
        if not r["path"] or not os.path.isfile(p):
            err(f"{r['id']}: status={r['status']} but file missing: {r['path']}")
        else:
            text = open(p, encoding="utf-8").read()
            if not text.startswith("---"):
                err(f"{r['id']}: skill file lacks frontmatter")
            for key in ("id:", "title_ar:", "title_en:", "status:", "platform:", "## سجل الاختبار",
                        "## النتيجة المتوقعة", "## التنفيذ حسب المنصة",
                        "## الأدوات المطلوبة", "## قائمة الجودة"):
                if key not in text:
                    err(f"{r['id']}: skill file missing {key!r}")
            fm_id = re.search(r"^id:\s*(\S+)", text, re.M)
            if fm_id and fm_id.group(1) != r["id"]:
                err(f"{r['id']}: frontmatter id mismatch {fm_id.group(1)}")

# 3) Licence register: header + every row must name a licence
reg_path = os.path.join(ROOT, "assets/register.csv")
if not os.path.exists(reg_path):
    err("MISSING assets/register.csv")
else:
    with open(reg_path, newline="", encoding="utf-8") as f:
        reg = list(csv.reader(f))
    if not reg or reg[0][:2] != ["asset_id", "path_or_url"]:
        err("assets/register.csv: bad header")
    for i, line in enumerate(reg[1:], start=2):
        if line and (len(line) < 5 or not line[4].strip()):
            err(f"assets/register.csv line {i}: empty licence field")

# 4) Original LICENSE preserved (presence check only — content untouched by design)
if not os.path.isfile(os.path.join(ROOT, "LICENSE")):
    err("MISSING root LICENSE (original file must be preserved)")

# 5) Standards exist
for needed in ("README.md", "CONTRIBUTING.md", "docs/standards/SKILL-TEMPLATE.md",
               "docs/standards/TOOL-DOC-TEMPLATE.md", "docs/standards/LICENSING.md",
               "docs/compatibility/COMPATIBILITY.md"):
    if not os.path.isfile(os.path.join(ROOT, needed)):
        err(f"MISSING {needed}")

# 6) Phase 3 technique catalogues: exact counts + unique ids
for fname, prefix, expected in (
        ("docs/catalogue/techniques-cinematic-transitions.csv", "CTR", 200),
        ("docs/catalogue/techniques-kinetic-typography.csv", "KTY", 300),
        ("docs/catalogue/techniques-visual-identity.csv", "VID", 100)):
    fpath = os.path.join(ROOT, fname)
    if not os.path.isfile(fpath):
        err(f"MISSING {fname}")
        continue
    with open(fpath, newline="", encoding="utf-8") as f:
        trows = list(csv.DictReader(f))
    tids = [t["technique_id"] for t in trows]
    if len(trows) != expected:
        err(f"{fname}: {len(trows)} rows, expected {expected}")
    if len(set(tids)) != len(tids):
        err(f"{fname}: duplicate technique ids")
    if not all(t.startswith(prefix + "-") for t in tids):
        err(f"{fname}: bad technique id prefix")

# 7) Completion-pass gates: full template sections on every draft + INDEX sync
TEMPLATE_SECTIONS = (
    "## النتيجة (Outcome)",
    "## متى تستخدمه ومتى لا (When / when not to use it)",
    "## الإعدادات (Setup)",
    "## الخطوات (Steps)",
    "## أخطاء شائعة (Common failures)",
    "## تمرين القبول (Exercise + acceptance checklist)",
    "## الاستخدام الإنتاجي (Production use)",
    "## القيود والترخيص (Limitations & licensing)",
    "## English summary",
)
for r in rows:
    if r["status"] == "draft":
        text = open(os.path.join(ROOT, r["path"]), encoding="utf-8").read()
        for sec in TEMPLATE_SECTIONS:
            if sec not in text:
                err(f"{r['id']}: pilot missing template section {sec!r}")

from collections import defaultdict
by_track = defaultdict(list)
for r in rows:
    if r["status"] == "draft":
        by_track[r["track_folder"]].append(r["id"])
for tfolder, draft_ids in by_track.items():
    ipath = os.path.join(ROOT, "skills", tfolder, "INDEX.md")
    if not os.path.isfile(ipath):
        err(f"INDEX missing for track {tfolder}")
        continue
    itext = open(ipath, encoding="utf-8").read()
    for did in draft_ids:
        if did not in itext:
            err(f"{tfolder}/INDEX.md: draft {did} not listed")
    mentioned = set(re.findall(r"MG-[A-Z0-9]{2,3}-\d{3}", itext))
    extra = mentioned - set(draft_ids)
    if extra:
        err(f"{tfolder}/INDEX.md: lists non-draft/stale ids {sorted(extra)[:5]}")

from collections import Counter
counts = Counter(r["status"] for r in rows)
print(f"catalogue: {len(rows)} rows | statuses: {dict(counts)}")
if errors:
    print(f"\nVALIDATION FAILED ({len(errors)} problems):")
    for e in errors[:50]:
        print(" -", e)
    sys.exit(1)
print("VALIDATION PASSED")
