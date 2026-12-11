# Documentation Template Specification (`docs_template_spec.md`)

This document dictates the required structure and formatting for `README.md` and `CHANGELOG.md` in **Vampire Spawn Duel** (`prog3_game`).

---

## 1. `README.md` Template

```markdown
# Vampire Spawn Duel (Python 3) — BSIT2-1 Group 3

A two-player text-based duel game simulating a formal fight between two vampire spawns for ascension to Vampire Lord, featuring a pure rules engine with two views (PDF-compliant plain CLI and a full-screen curses TUI).

---

## Key Features
- **Pure Rules Engine (`engine.py`):** Decoupled state machine with zero I/O, driving both views identically.
- **PDF-Compliant Plain View (`plain_view.py`):** Exact sample-run output, strict uppercase move validation, and forced zero-energy turn skipping.
- **Full-Screen Curses TUI (`tui_view.py`):** Pokemon-style battle arena with HP/energy bars, ASCII sprites, animations, and scrolling battle log.
- **Standalone Procedural Version (`vampire_duel_plain.py`):** Self-contained CLI using parallel lists and functions.

---

## Project Structure
[Insert ASCII directory tree matching master_compliance_blueprint.md §5]

---

## Strict Specification Compliance
1. **Zero Loop-Control Statements:** No `break`, `continue`, `pass`, or `exit` anywhere in Python source files.
2. **Standard Library Only:** Zero external runtime packages (optional `windows-curses` on Windows for `--view tui`).
3. **Exact Combat & Rest Rules:** Health starts at `100` (uncapped); Energy starts and caps at `50`; 3-round night cycle with Full (`+25 HP / +20 EN`) and Partial (`+20 HP / +13 EN`) rest.

---

## Run & Verification Commands

    # Compile check
    python3 -m py_compile main.py engine.py plain_view.py tui_view.py vampire_duel_plain.py

    # Run plain-text CLI (default)
    python3 main.py

    # Run full-screen curses TUI
    python3 main.py --view tui

    # Run standalone procedural CLI
    python3 vampire_duel_plain.py
```

---

## 2. `CHANGELOG.md` Template

Every feature or fix PR MUST prepend a new entry under the main title in `CHANGELOG.md`:

```markdown
# Project Changelog

All notable changes, milestones, and documentation updates for `prog3_game` are documented chronologically in this file.

---

## [YYYY-MM-DD] - [Feature Scope]

### Added
- **[Component/File]:** Brief description of what was added.

### Changed
- **[Component/File]:** Brief description of modified behavior or refactor.

### Fixed
- **[Component/File]:** Brief description of bug resolved.
```
