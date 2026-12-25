> ⚠️ **SUPERSEDED TAXONOMY (2026-12-25):** Owner decisions (Arabic-primary, Android-only,
> no AE testing claimed) replaced this v1 taxonomy with
> [`IMPLEMENTATION-PLAN-v2.md`](./IMPLEMENTATION-PLAN-v2.md) (16 tracks, platform-independent core).
> This v1 file is retained as history — do not build from its §2 counts.

# Implementation Plan — Motion Graphics Knowledge & Development Library

**Based on:** [Repository Audit](../../docs/audit/REPOSITORY-AUDIT.md) · 2026-12-25
**Repo:** `sarsds78-glitch/-` · **Baseline:** 1 file (`LICENSE`, MIT), 1 commit (`ab7aaae`)
**Status:** ⛔ Proposal — **nothing in this plan is created/committed without owner approval** (per brief)

---

## 0. Principles (non-negotiables)

1. **Verified-only catalogue.** A skill/tool is listed only when its files exist, its
   instructions were followed on a stated AE version/OS, and its result was checked.
   Roadmap entries are labelled *Planned*, never presented as existing.
2. **Production-first.** Every skill ends in something usable in real client/social/
   explainer work — not theory for its own sake. Includes deliverable & QC criteria.
3. **Text-first, binary-aware.** Scripts/expressions/docs as reviewable text.
   `.aepx` (XML) preferred over binary `.aep` for examples; `.ffx/.mogrt` only with
   a metadata sidecar (author, AE version built on, licence, how to rebuild).
4. **Licence hygiene.** MIT (existing `LICENSE`) covers original work. Fonts, stock,
   music, paid presets and AI outputs each need a provenance line — nothing enters
   the repo without one.
5. **Pilot before bulk.** 1,100 shallow stubs would be a liability. We prove the
   template on a gold-standard pilot, then scale behind quality gates.
6. **Honest environment limits.** This sandbox has no After Effects (Linux, verified).
   Scripts get static checks here + a manual in-AE test protocol there; a skill is
   only marked *Verified* after the in-AE pass is recorded.
7. **Preserve the original.** `LICENSE` stays byte-identical. All additions are additive.

---

## 1. Proposed information architecture

```
.
├── LICENSE                        ← existing, untouched (MIT, © 2026 Aboodstrong)
├── README.md                      ← Phase 1: mission, map, quick-start, status badges
├── CONTRIBUTING.md                ← Phase 1: how to add a skill/tool, review checklist
├── CHANGELOG.md                   ← Phase 1: versioned library releases
├── .gitignore                     ← Phase 1: AE caches/renders/media scratch (see §7)
├── docs/
│   ├── audit/                     ← this audit + inventory.json  (exists, uncommitted)
│   ├── planning/                  ← this plan + roadmap charts
│   ├── standards/
│   │   ├── SKILL-TEMPLATE.md      ← the per-skill standard (§3)
│   │   ├── TOOL-DOC-TEMPLATE.md   ← the per-tool standard (§4)
│   │   └── LICENSING.md           ← provenance rules, asset register format
│   ├── workflows/                 ← end-to-end production pipelines (brief → delivery)
│   └── compatibility/             ← AE × OS × feature test matrix (filled, never assumed)
├── skills/                        ← the 1,100-skill library (§2), one folder per skill
│   ├── 01-foundations/            MG-FND-001 …
│   ├── 02-keyframes-graph-easing/ MG-KEY-001 …
│   ├── 03-expressions/            MG-EXP-001 …
│   ├── 04-extendscript-automation/ MG-SCR-001 …
│   ├── 05-panels-tooling/         MG-PNL-001 …
│   ├── 06-2d-animation/           MG-2D-001 …
│   ├── 07-3d-camera-light/        MG-3D-001 …
│   ├── 08-typography-kinetic/     MG-TYP-001 …
│   ├── 09-transitions-cinematic/  MG-TRN-001 …
│   ├── 10-branding-visual-id/     MG-BRD-001 …
│   ├── 11-color-light-compositing/ MG-COL-001 …
│   ├── 12-sound-audio-sync/       MG-SND-001 …
│   ├── 13-render-delivery-qc/     MG-RND-001 …
│   ├── 14-ai-assisted-production/ MG-AI-001 …
│   └── 15-professional-practice/  MG-PRO-001 …
├── scripts/                       ← reusable code (each with tool doc, §4)
│   ├── jsx/                       ← ExtendScript (.jsx, ES3-safe)
│   ├── expressions/               ← copy-paste expression snippets (text)
│   └── panels/                    ← CEP/UXP (only after JSX core is proven)
├── presets/                       ← .ffx/.mogrt + mandatory .md sidecar per preset
├── templates/                     ← project templates (.aepx preferred) + sidecars
├── examples/                      ← worked end-to-end pieces tying skills together
├── assets/
│   ├── register.csv               ← provenance/licence line per asset (§6)
│   └── (media itself only if licence-clean; else links + instructions)
├── tools/
│   └── validators/                ← frontmatter/link/licence-register checkers (Node/Python)
└── .github/
    ├── ISSUE_TEMPLATE/            ← skill proposal, bug-in-AE-version, asset request
    └── workflows/                 ← CI: markdown links, JSON validity, skill-ID uniqueness
```

Naming rule: folder `MG-XXX-NNN-short-slug/`, files inside:
`README.md` (the skill), optional `expression.txt` / `script.jsx`,
optional `exercise/` inputs, `expected/` reference renders (licence-clean only).

---

## 2. The 1,100-skill roadmap (taxonomy, counts, dependencies)

**Target: 1,100 skills** — deliberately above 1,000 to allow retirement/merging
without dropping below the goal. Counts are *capacity targets per track*, finalised
as an enumerated catalogue in Phase 1/2 (see §8). No skill below exists yet.

| Track | ID prefix | Skills | Covers brief § | Depends on |
|---|---|---:|---|---|
| 01 Foundations & AE core workflow | `MG-FND` | 80 | 2,3 | — |
| 02 Keyframes, Graph Editor, easing & timing | `MG-KEY` | 90 | 4 | 01 |
| 03 Expressions | `MG-EXP` | 110 | 4,1 | 02 |
| 04 ExtendScript automation (.jsx) | `MG-SCR` | 80 | 1 | 03 basics |
| 05 Panels & tooling (CEP/UXP, batch) | `MG-PNL` | 40 | 1,10 | 04 |
| 06 2D animation | `MG-2D` | 100 | 3,2 | 01–02 |
| 07 3D, cameras & lighting in AE | `MG-3D` | 90 | 3,5 | 01–02 |
| 08 Typography & kinetic typography | `MG-TYP` | 90 | 6 | 01–02 |
| 09 Transitions & cinematic camera | `MG-TRN` | 80 | 5 | 07 |
| 10 Visual identity & branding motion | `MG-BRD` | 70 | 7 | 06,08 |
| 11 Colour, light, compositing & finishing | `MG-COL` | 90 | 8 | 06–07 |
| 12 Sound design & audio synchronisation | `MG-SND` | 50 | 9 | 02 |
| 13 Render, export, delivery & QC | `MG-RND` | 40 | 2,8 | 01 |
| 14 AI-assisted production (guardrailed) | `MG-AI` | 60 | 10 | 04,11,12 basics |
| 15 Professional practice & client delivery | `MG-PRO` | 30 | 2 | 13 |
| **Total** | | **1,100** | | |

Arithmetic check: 80+90+110+80+40+100+90+90+80+70+90+50+40+60+30 = **1,100**.

### 2.1 Sub-domain map (what fills each track — planned, to be enumerated)

- **01 Foundations (80):** interface & workspace, project/comp standards, layers &
  parenting, masks & mattes, shape layers, text fundamentals, solids/nulls/adjustment
  layers, precomps, time/remapping concepts, file organisation, performance & previews.
- **02 Keyframes/Graph/Easing (90):** spatial vs temporal interpolation, Easy Ease
  families, graph-editor speed/value curves, anticipation/overshoot/settle patterns,
  hold keys & stepped time, motion blur control, retiming, loop/overshoot timing charts.
- **03 Expressions (110):** value-at-time, wiggle/loopOut families (with their failure
  modes), link-to-layer & pick-whip patterns, maths/trig helpers, `time` & markers,
  random-with-seed control, slingshot/spring rigs, auto-orientation, data-driven
  (CSV/JSON values in-comp), performance pitfalls, expression debugging.
- **04 ExtendScript (80):** project/comp/layer APIs, batch renaming/relabelling,
  generating comps from data, keyframe writing, marker/audio-marker workflows,
  ScriptUI dialogs, error handling & undo groups, ES3-safe coding constraints.
- **05 Panels/Tooling (40):** CEP→UXP migration path, panel install/uninstall,
  local-file rendering queues, watch-folder batch jobs, naming/export automation.
- **06 2D Animation (100):** squash & stretch, follow-through, shape-layer rigs,
  trim-paths drawing animation, character/object cycles, walk/run cycles (stylised),
  line boil/texture, stop-motion-on-twos techniques, layer-style vs effects.
- **07 3D/Camera/Light (90):** 2.5D parallax, true-3D space, camera rigs (null-based),
  focal-length storytelling, depth of field settings, 3-point lighting in AE,
  shadows/materials limits, extruded text/shapes, C4D-renderer basics & its limits.
- **08 Typography (90):** per-character animation (range selectors), kinetic type
  systems, text-on-path, type masking/reveals, tracking/leading animation,
  lower-thirds & title systems, multilingual/Arabic-script considerations
  (shaping, RTL — flagged as test-required, never assumed).
- **09 Transitions/Cinematic (80):** whip-pan & match-cut logic, mask transitions,
  light-leak/colour-dip grammar, camera move recipes (dolly/pan/crane feel in 2.5D),
  speed-ramping with graph editor, seamless-loop construction.
- **10 Branding (70):** logo reveal systems, brand-motion tokens (durations/easings),
  icon animation sets, end-card/call-to-action systems, social template systems.
- **11 Colour/Comp (90):** exposure/contrast builds, LUT workflow & its limits,
  colour correction order, glow/bloom discipline, grain/halation finishing,
  screen/light blending comp, clean-up & edge work, HDR/scope-reading basics.
- **12 Sound (50):** marker-driven beat sync, waveform reading, ducking-by-hand,
  whoosh/riser placement grammar, loudness targets per platform (verify current
  platform specs at publication), audio-comp organisation. *No bundled music
  without a licence line.*
- **13 Render/QC (40):** Render Queue vs Media Encoder choices, codec/resolution
  ladders per platform, alpha workflows, frame-check QC lists, naming/versioning.
- **14 AI-Assisted (60):** where AI genuinely helps (storyboards, rotoscoping aids,
  upscaling, transcription/captions, variant generation) — each skill includes
  input-licence checks, output provenance, human QC, and disclosure notes.
  No skill may recommend scraping or unlicensed training inputs.
- **15 Professional Practice (30):** brief-to-motion pipeline, revisionVersioning,
  handoff packages, accessibility (captions/flashing-content caution), archiving.

### 2.2 Why this order

Foundations → timing → expressions → scripting is a strict dependency chain
(each track's skills *use* the previous track's). 2D/3D/typography/transitions
branch from that trunk; colour/sound/render finish the pipeline; AI skills come
last because they *compose* earlier skills and carry the heaviest licence/QC burden.

---

## 3. Skill standard (every one of the 1,100 must pass this)

File: `skills/<track>/MG-XXX-NNN-slug/README.md` with YAML frontmatter + body:

```yaml
id: MG-EXP-001            # immutable, unique
title: "Looping drift with bounded offset"
track: 03-expressions
level: intermediate       # foundation | intermediate | advanced | expert
status: planned           # planned | draft | in-review | verified | deprecated
ae_versions_tested: []    # filled ONLY after real AE test (never guessed)
operating_systems_tested: []
prerequisites: [MG-KEY-###]
related: []
estimated_minutes: 0
has_script: false
has_expression_file: false
asset_licences: []        # links into assets/register.csv
```

Body sections (all mandatory): **Outcome** (what you'll be able to do) ·
**When to use / when not to** · **Inputs** (comp/layer setup, exact settings) ·
**Steps** (numbered, frames/durations specified) · **Expression/script** (if any,
with line comments on *why*) · **Common failures** (3+ real ones) ·
**Exercise** (≤30 min, with acceptance checklist) · **Production use** (real-world
application) · **Limitations** · **Licence/assets** · **Test record** (who tested,
AE version, OS, date, result — empty until tested).

---

## 4. Tool standard (for every script/panel/preset added)

Directly implements the brief's per-tool documentation requirements:

1. **Name & purpose** — one sentence + the production problem it removes.
2. **Installation** — exact steps per OS; install path; how to uninstall.
3. **How to use it** — inputs, selection order, UI walkthrough.
4. **Practical examples** — a worked before/after tied to a named skill ID.
5. **Compatibility & dependencies** — AE versions *tested* (list), OS tested,
   required panels/plugins (declared, minimised; "no third-party plugin" stated
   explicitly when true), ExtendScript vs UXP status.
6. **Limitations** — known failure modes, undo behaviour, selection assumptions.
7. **Licensing** — MIT (repo default) or declared exception; asset provenance links.

Example skeleton lives in `docs/standards/TOOL-DOC-TEMPLATE.md` (Phase 1).

---

## 5. Editing / technical standards

- **ExtendScript:** ES3-safe subset only (no `let/const`, arrow functions, template
  literals, modules). `app.beginUndoGroup/endUndoGroup` mandatory. IDs/comments in
  plain ASCII in code; docs may be EN/AR/bilingual per owner decision (§9).
- **Expressions:** must degrade gracefully (no errors on missing layer — use
  try-free guard patterns appropriate to AE's expression engine); seeded randomness
  preferred over unseeded `random()` where repeatability matters.
- **Language/format:** numbered steps, explicit frame counts at a *stated* fps,
  resolution stated for every exercise. No "just eyeball it" without a tolerance.
- **Accessibility:** colour-only instructions always paired with values/labels;
  flashing/strobe effects flagged with a caution.

---

## 6. Licensing & provenance governance

- `assets/register.csv` columns: `asset_id, path, type, source, licence, licence_url,
  commercial_use, redistribution_ok, added_by, date, notes`.
- **Gate:** CI fails if a skill/preset references an asset with no register row,
  or a row with empty licence. Paid presets/fonts/music are *linked + how-to-obtain*,
  never vendored, unless their licence explicitly permits redistribution.
- AI-assisted skills (Track 14) must record: tool, input provenance, output terms,
  and the human QC step. Marketing claims about any AI tool require a dated source.

---

## 7. `.gitignore` intent (Phase 1, tuned for AE)

Ignore: render outputs, preview cache, `*.aep` autosave/backup artefacts
(`Autosave/`, `*.aea`), OS junk, `node_modules/`, scratch media.
**Never** ignore tracked skill sources, templates, or the licence register.
Binary `.aep/.ffx` under `templates/`/`presets/` are excepted deliberately,
each with its `.md` sidecar — or they don't enter.

---

## 8. Phased implementation & quality gates

| Phase | Deliverables | Exit gate (all must pass) |
|---|---|---|
| **0 — Audit** (this turn) | `docs/audit/REPOSITORY-AUDIT.md` + `inventory.json` + this plan | Owner confirms audit is accurate |
| **1 — Scaffold & standards** | `README.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, `.gitignore`, `docs/standards/*` (skill + tool templates, licensing), folder skeleton, ID catalogue enumerating all 1,100 `planned` skills, CI validators (ID uniqueness, frontmatter, register completeness) | Validators run green on empty-but-valid catalogue; `LICENSE` untouched; owner approves templates |
| **2 — Gold pilot** | 12 skills (one per major track 01–12) written to full §3 standard + 2 scripts (1 expression lib, 1 `.jsx`) + 1 worked `examples/` piece; in-AE test protocol executed by owner | Pilot reviewed for tone/depth; AE test records filled for ≥2 scripts; template revised if needed |
| **3 — Core trunk** | Tracks 01–05 complete (400 skills), expression library, first panel only if JSX core proves stable | Each skill: steps + exercise + failure modes; scripts pass AE protocol |
| **4 — Production tracks** | Tracks 06–10 complete (430 skills) | As above + reference renders licence-clean |
| **5 — Finishing tracks** | Tracks 11–13 + 15 complete (210 skills) | As above + QC checklists dry-run on `examples/` |
| **6 — AI-assisted** | Track 14 (60 skills) with provenance rules enforced | Licence register complete for every AI example |
| **7 — Hardening & release** | Generated index/catalogue (JSON+CSV+MD table from frontmatter), search page, `v1.0.0` library release, docs site optional ( owner decision) | Full validator + link check green; release notes published |

**Counting discipline:** the "1,100" figure is only ever reported as
*planned → draft → verified* counts, generated from frontmatter — never hand-typed
marketing numbers.

**AE test protocol (per script/skill, owner-run until an AE-equipped runner exists):**
fresh comp at stated settings → run/apply exactly as written → undo → re-run →
break it (wrong selection/missing layer) → record AE version, OS, result, date in
the skill's Test record. Status stays `draft` until this is done.

---

## 9. Decisions needed from the owner (blockers for Phase 1)

1. **Documentation language:** English only · Arabic only · Bilingual (EN primary) ·
   Bilingual (AR primary). *Given the repo description is Arabic, bilingual is the
   natural default — but it's the owner's call.*
2. **AE version(s) + OS** you actually run (Windows/macOS; AE 2023/2024/2025…) —
   defines the test matrix; nothing will be *claimed* compatible beyond it.
3. **Primary use-case** (freelance client work / social content / ads / explainer /
   education) — orders Track 14/10 content and QC defaults.
4. **Repo name:** keep `-`, or rename (e.g. `ae-motion-library`)? Renaming is
   owner-only on GitHub; this plan does not presume it.
5. **Trimming:** any of the 15 tracks out of scope? (§2 target recounts instantly.)

---

## 10. Immediate next step (pending approval)

On approval of §9 decisions: execute **Phase 1 only** — scaffold + standards +
1,100-row `planned` catalogue + validators — then stop and present for review
before Phase 2 writes a single skill. No commits are made until you say so.

---

*End of plan. Baseline fact base: docs/audit/REPOSITORY-AUDIT.md (verified 2026-12-25).*
