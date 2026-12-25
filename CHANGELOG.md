# سجل التغييرات — Changelog

التنسيق: Keep a Changelog · الإصدارات: Semantic Versioning للمكتبة ككل.

## [Unreleased]

### Added — Completion pass (2026-12-25, pre-merge hardening of PR #1)
- Full audit of all 95 PR files — see `docs/audit/COMPLETION-REVIEW-2026-12-25.md`.
- Completed **107 missing template sections** across 35 existing pilots; every draft now carries the full skill template (when/when-not, setup, acceptance exercise, production use included).
- **12 new complete pilot skills** in previously underrepresented tracks (KEY-002/003, 2D-002/003, COL-002/003, AND-001/002, DEL-001/002, PRO-001/002) — catalogue now **48 draft / 1,052 planned / 0 verified**.
- All 16 track `INDEX.md` pilot lists regenerated from the catalogue (they were stale, listing only the original Phase 2 pilot per track).
- Validator strengthened with two new gates: full-template-section presence for every draft, and INDEX↔catalogue pilot-list sync. Heading/format fixes applied (incl. a diacritic that broke a required-heading match).
- README counts updated; completion sections appended to `EXPANSION-ROADMAP.md` and `PHASE3-SEARCH-INDEX.md`.


### Added — Phase 3 Professional Production Library (2026-12-25; committed in PR #1 — awaiting merge approval)
- 24 new draft pilot skills across 8 categories (transitions ×3, camera/3D ×3, kinetic typography ×3, visual identity ×3, VFX ×3, advertising ×3, AI video ×3, sound design ×3) — occupying existing planned catalogue slots (no duplicates); catalogue now 36 draft / 1,064 planned / 0 verified.
- Technique catalogues: `techniques-cinematic-transitions.csv` (200, CTR) · `techniques-kinetic-typography.csv` (300, KTY) · `techniques-visual-identity.csv` (100, VID) + `TECHNIQUE-CATALOGUES.md` (documented parameter axes; rows are catalogued, not full docs).
- `PHASE3-SEARCH-INDEX.md` (24 pilots by category/difficulty/platform) · `PROFESSIONAL-ADVERTISING-PRODUCTION.md` · `AI-VIDEO-PROMPTING-WORKFLOWS.md`.
- Existing 12 pilots completed with Required-tools + Quality-checklist sections; skill template and validator updated to enforce all Phase 3 fields and technique-catalogue counts. Validator standards list expanded (a Phase 2 edit that had failed to apply was repaired).
- Roadmap updated with Phase 3 wave progress. Committed and pushed to `arena/4ee17a4f-repo` as PR #1 (commit `afc9eb6`), then completed further by the completion pass above.

### Added — Professional Quality Review (2026-12-25, pre-commit)
- `docs/audit/QUALITY-REVIEW-2026-12-25.md`: per-skill accuracy/completeness/usefulness review of all 12 pilots, issues found and fixes applied.
- `docs/standards/PLATFORM-SEPARATION.md`: Layer A (independent) / B (Android) / C (desktop-only) separation standard.
- `docs/workflows/ANDROID-PRODUCTION-PLAYBOOK.md`: 3 real-world Android production pieces (15s product reel · 30s explainer · 6s brand intro 16:9+9:16).
- `docs/workflows/VISUAL-STORYTELLING-CINEMATIC-MOVEMENT.md`: story beats, simulated camera moves, transition taxonomy, advanced motion design.
- `docs/workflows/KINETIC-TYPOGRAPHY-SOUND-SYNC.md`: type levels, rhythmic system, Arabic-script verification protocol, beat-grid/SFX/ducking/loudness/captions.
- `docs/workflows/AI-VIDEO-PRODUCTION-LICENSING.md`: per-tool licence table, attribution/disclosure decision path, defect catalogue.
- `docs/checklists/PRODUCTION-QC-9x16-16x9.md`: pass/fail QC gates for both ratios.
- `docs/catalogue/EXPANSION-ROADMAP.md`: wave-based 1,100-skill expansion plan with exit gates.
- All 12 pilot skills deepened: measurable Expected-result + Platform-implementation (A/B/C) sections; FND-001 Staging mistranslation fixed; Skill template updated to require both new sections; validator now enforces them.

### Added — Phase 0 (Audit, 2026-12-25)
- `docs/audit/REPOSITORY-AUDIT.md` + `inventory.json`: verified baseline —
  the original repo contained only `LICENSE` (MIT, © 2026 Aboodstrong), 1 commit.

### Added — Phase 1 (Scaffold, pending owner commit approval)
- `README.md`, `CONTRIBUTING.md`, `.gitignore`
- `docs/standards/`: SKILL-TEMPLATE, TOOL-DOC-TEMPLATE, LICENSING
- `docs/catalogue/skills-catalogue.csv`: 1,100 slots (12 draft + 1,088 planned)
- `docs/compatibility/COMPATIBILITY.md`: honest platform matrix (0 verified)
- `docs/planning/OWNER-DECISIONS-2026-12-25.md`: Arabic-primary, Android-first,
  no AE testing claimed, balanced pilot
- `docs/planning/IMPLEMENTATION-PLAN-v2.md`: 16-track, platform-independent taxonomy
- `assets/register.csv` (header): asset licence/provenance register
- `tools/validators/validate_library.py`: automated library checks

### Added — Phase 2 (Gold Pilot, draft — untested)
- 12 pilot skills (FND, KEY, 2D, TYP, TRN, BRD, COL, VFX, SND, MOB, AI, AE) — all `status: draft`
- Draft desktop tool: `scripts/jsx/MG-SCR-DRAFT-001_batch-rename-selected-layers.jsx`
  (+ tool doc) — ⚠️ requires Windows/macOS, **untested in After Effects**
- `examples/vertical-launch-15s/`: worked blueprint (not rendered media)

### Notes
- `LICENSE` (original file) is preserved byte-for-byte.
- Nothing in this release is marked `verified` — see each skill's Test record.
