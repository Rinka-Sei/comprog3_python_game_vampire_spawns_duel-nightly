# ADR-001: Single Pure Rules Engine, Dual Views & Condition-Driven Loops

**Status:** Accepted  
**Date:** 2026-12-12  
**Context:** BSIT2-1 Programming Project (PART 1 FINALS) — *Vampire Spawn Duel* (`prog3_game`)

---

## 1. Context

The project must satisfy two competing needs:
1. **Strict Academic Specification:** A Python 3 plain-text CLI matching `context/BSIT2-1 Project Specifications_FINALS.pdf` Sample Runs 1–4 line for line, using **only** the Python standard library and **zero** loop-control statements (`break`, `continue`, `pass`, `exit`).
2. **Rich Interactive Experience & Single-File Submission:** A full-screen terminal UI (`--view tui`) for interactive play, plus a single-file procedural CLI (`vampire_duel_plain.py` / `GROUP3_Vampire Spawns Duel.ipynb`) suitable for standalone notebook submission.

---

## 2. Decisions

### Decision 1: Pure `engine.py` Decoupled from I/O
- All game state (`Fighter`, `Duel`), move definitions (`MOVES`), combat resolution (`play_round`), and rest logic (`rest`) live in `engine.py` with **zero** `print()`, `input()`, or `curses` dependencies.
- Both `plain_view.py` and `tui_view.py` drive the exact same `Duel` state machine via `RoundReport` and `RestReport` value objects.

### Decision 2: Standalone Procedural CLI & Notebook Submission
- `vampire_duel_plain.py` (and its embedded copy in `GROUP3_Vampire Spawns Duel.ipynb`) implements the exact same rules using only functions and parallel lists so the submitted `.ipynb` runs standalone in Jupyter/Colab with zero external files.

### Decision 3: Pure Condition-Driven Loops
- All iteration across `engine.py`, `plain_view.py`, `tui_view.py`, `vampire_duel_plain.py`, `test_plan_suite.py`, `tests/`, and `GROUP3_Vampire Spawns Duel.ipynb` uses explicit loop conditions and boolean flags with **zero** `break`, `continue`, `pass`, or `exit()` calls.

### Decision 4: Post-Combat Evaluation & Dodge/Drain-Life Interaction
- Knockouts (`health <= 0`) are evaluated **after** both damage and `Drain Life` healing are applied and **before** the 3-round rest check (matching Test Plan Cases #12, #17, and #25).
- `Dodge: Bat Form` (`C`) negates incoming damage and cancels the opponent's `Drain Life` self-heal (matching Test Plan Case #34).

---

## 3. Consequences

- **Positive:** Rules are verified once in `engine.py` and mirrored in `vampire_duel_plain.py`; `check_compliance.sh` enforces zero I/O in `engine.py`, stdlib-only imports, and zero loop-control statements on every change.
- **Trade-off:** Updating a game rule requires updating both `engine.py` and `vampire_duel_plain.py` (plus regenerating the `.ipynb`), which is mitigated by parity tests in `tests/test_engine_and_procedural.py`.
