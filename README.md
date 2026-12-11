# Vampire Spawn Duel (Python 3) — BSIT2-1 Group 3

A two-player text-based duel game simulating a formal fight between two vampire spawns for ascension to Vampire Lord, featuring a pure rules engine with two views (PDF-compliant plain CLI and a full-screen curses TUI), a self-contained Jupyter/Colab submission notebook, and an automated compliance test suite.

---

## Key Features
- **Pure Rules Engine (`engine.py`):** Decoupled state machine with zero I/O, driving both views identically.
- **PDF-Compliant Plain View (`plain_view.py`):** Exact sample-run output, strict uppercase move validation (`A`–`E`), and forced zero-energy turn skipping.
- **Full-Screen Curses TUI (`tui_view.py`):** Pokemon-style battle arena with HP/energy bars, ASCII sprites, animations, and scrolling battle log.
- **Standalone Procedural Version (`vampire_duel_plain.py`):** Self-contained CLI using parallel lists and condition-driven loops.
- **Submission Artifacts:** Self-contained notebook ([`GROUP3_Vampire Spawns Duel.ipynb`](GROUP3_Vampire%20Spawns%20Duel.ipynb)) and completed test plan ([`GROUP3_Vampire Spawns Duel.xlsx`](GROUP3_Vampire%20Spawns%20Duel.xlsx)).

---

## Project Structure

```text
prog3_game/
├── main.py                              # Unified CLI entry point (--view plain | tui)
├── engine.py                            # Pure rules engine (Fighter, Move, Duel)
├── plain_view.py                        # View 1: PDF-compliant plain-text CLI
├── tui_view.py                          # View 2: Full-screen curses TUI
├── vampire_duel_plain.py                # Standalone procedural Python 3 CLI version
├── GROUP3_Vampire Spawns Duel.ipynb     # Self-contained submission notebook
├── GROUP3_Vampire Spawns Duel.xlsx      # Completed FINALS Test Plan (61/61 passing)
├── test_plan_suite.py                   # Automated Test Plan suite (Cases #1-#36)
├── tests/
│   └── test_engine_and_procedural.py    # Unit tests for engine.py & procedural parity
├── check_compliance.sh                  # Automated compliance & guard-rail audit script
├── context/                             # Specs, PDF, Test Plan, and guard rails
├── docs/
│   └── ADR-001-single-engine-dual-view.md  # Architecture Decision Record
├── CHANGELOG.md                         # Chronological project changelog
├── LICENSE                              # MIT License
└── README.md                            # Project documentation
```

---

## Strict Specification Compliance
1. **Zero Loop-Control Statements:** No `break`, `continue`, `pass`, or `exit` anywhere in Python source files.
2. **Standard Library Only:** Zero external runtime packages (optional `windows-curses` on Windows for `--view tui`).
3. **Exact Combat & Rest Rules:** Health starts at `100` (uncapped); Energy starts and caps at `50`; 3-round night cycle with Full (`+25 HP / +20 EN`) and Partial (`+20 HP / +13 EN`) rest.

---

## Run & Verification Commands

```bash
# Compile check
python3 -m py_compile main.py engine.py plain_view.py tui_view.py vampire_duel_plain.py

# Run plain-text CLI (default)
python3 main.py

# Run full-screen curses TUI (requires >= 80x24 terminal)
python3 main.py --view tui

# Run standalone procedural CLI
python3 vampire_duel_plain.py

# Run full compliance audit & unit tests
./check_compliance.sh
```
