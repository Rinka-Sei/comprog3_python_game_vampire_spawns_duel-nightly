# Build, Runtime & Execution Specification (`build_spec.md`)

This document dictates the runtime environment, dependency constraints, and execution/verification commands for **Vampire Spawn Duel** (`prog3_game`).

---

## 1. Python Version & Encoding Constraints

- **Runtime:** Python 3.8+ (Python 3 standard library).
- **Encoding:** UTF-8 for all `.py` and `.md` files.
- **Loop-Control Constraint:** Zero `break`, `continue`, `pass`, or `exit` statements in any `.py` file.

---

## 2. Dependency Constraints

- **Rule:** Zero external runtime dependencies.
- **Allowed Packages:**
  - **Linux / macOS:** Python 3 standard library only (`argparse`, `collections`, `curses`, `dataclasses`, `locale`, `os`, `textwrap`, `typing`, `unittest`).
  - **Windows (TUI only):** `windows-curses` (`pip install windows-curses`) is the sole optional package, required only because Windows Python does not bundle `curses`. Plain-text mode (`python main.py`) requires zero external packages on all platforms.
- **Prohibited:** Third-party UI frameworks (`rich`, `textual`, `blessed`), game engines (`pygame`), or external test/mocking libraries when standard-library `unittest` suffices.

---

## 3. Entry Points & Execution Commands

```bash
# Syntax / bytecode check
python3 -m py_compile main.py engine.py plain_view.py tui_view.py vampire_duel_plain.py

# Run PDF-required plain-text view (default)
python3 main.py
python3 main.py --view plain

# Run standalone procedural plain-text version
python3 vampire_duel_plain.py

# Run full-screen Pokemon-style curses TUI (requires >= 80x24 terminal)
python3 main.py --view tui

# Run standard-library unit tests (if tests/ exists)
python3 -m unittest discover -s tests -v
```
