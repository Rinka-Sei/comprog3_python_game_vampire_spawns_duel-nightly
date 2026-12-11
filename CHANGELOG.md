# Project Changelog

All notable changes, milestones, and documentation updates for `prog3_game` are documented chronologically in this file.

---

## [2026-12-12] - Documentation, Submission Artifacts & Automated Compliance

### Added
- **Documentation (`README.md`, `LICENSE`, `CHANGELOG.md`, `docs/ADR-001-single-engine-dual-view.md`):** Added project overview, MIT License, chronological changelog, and Architecture Decision Record.
- **Submission Notebook (`GROUP3_Vampire Spawns Duel.ipynb`):** Created self-contained Python 3 CLI notebook for Google Colab / Jupyter submission.
- **Completed Test Plan (`GROUP3_Vampire Spawns Duel.xlsx`):** Filled all 61 checklist rows (`Behaved as expected`, `100%` coverage, `65` normalized score) with case-specific comments for the `.ipynb` submission.
- **Compliance & Test Suite (`check_compliance.sh`, `test_plan_suite.py`, `tests/test_engine_and_procedural.py`):** Added automated `unittest` coverage (16 tests, 36/36 Test Plan cases) and AST/grep compliance audit script.
- **Context Specifications (`context/`):** Added `master_compliance_blueprint.md`, `agent_handoff.md`, `build_spec.md`, `llm_code_generation_spec.md`, `docs_template_spec.md`, `generation_guide.md`, and `starter_prompt.md`.

### Fixed
- **`test_plan_suite.py`:** Fixed scripted inputs in Checkpoints #1–#4 and #6 so duels terminate cleanly before `"N"` without raising `StopIteration`.
- **`check_compliance.sh`:** Switched loop-control detection to Python AST inspection so comments, docstrings, and assertion strings do not trigger false positives.
