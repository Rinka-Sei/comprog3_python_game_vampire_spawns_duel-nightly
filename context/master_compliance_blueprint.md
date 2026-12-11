# Vampire Spawn Duel — Master Compliance Blueprint (`master_compliance_blueprint.md`)

**Source of Truth** for **BSIT2-1 Programming Project (PART 1 FINALS)**: *Vampire Spawn Duel* (`prog3_game`).
Every rule in this document is traceable to `context/BSIT2-1 Project Specifications_FINALS.pdf` and `context/FINALS - Test Plan.md`.

---

## 1. Absolute Project Rules & Constraints (Non-Negotiable)

Any code added to or modified in this repository must strictly follow these rules. Violating loop-control or specification rules merits project deductions or failure.

| Rule | Requirement | Enforcement |
| :--- | :--- | :--- |
| **Python 3 Standard Library Only** | Use Python 3 standard library exclusively for core logic and views. | No third-party runtime packages (`pip` dependencies) in `engine.py`, `plain_view.py`, `vampire_duel_plain.py`, or `main.py`. Only `tui_view.py` uses `curses` (built-in on Linux/macOS; optional `windows-curses` on Windows). |
| **Zero Loop-Control Statements** | **No** `break`, `continue`, `pass`, or `exit` statements anywhere in Python source code. | Every loop must be driven purely by its loop condition. Static check: `grep -rnE '\b(break|continue|pass|exit)\b' *.py` must return zero code matches. |
| **Exact Mechanics & Math** | Health starts at `100` (uncapped above 100 via Drain Life / Rest); Energy starts at `50` and is capped at `50` (floored at `0`). | Constants and combat resolution in `engine.py` (and `vampire_duel_plain.py`) must match §3–§4 verbatim. |
| **Single-Engine / Dual-View Separation** | `engine.py` holds all game state and rules with **zero** `print()` or `input()` calls; `plain_view.py` and `tui_view.py` handle all I/O and presentation. | `grep -rnE '\b(print|input)\s*\(' engine.py` must return 0 results. |
| **Strict Move Input Validation** | Only uppercase `'A'`, `'B'`, `'C'`, `'D'`, or `'E'` are accepted in `plain_view.py` / `vampire_duel_plain.py`. | Lowercase (`'a'`), move names, numbers, or empty input must be rejected with `"Wrong Input. A, B, C, D, or E only."` and re-prompted until valid. |
| **Post-Combat Health Evaluation** | Player KO (`health <= 0`) is evaluated **after** all round damage, healing, and energy updates are applied, and **before** any 3-round rest check. | A player whose health drops to `0` from an attack but heals back above `0` via `Drain Life` survives and continues fighting. |
| **Play-Again Name Persistence** | Agreeing to play again resets health, energy, night counter, and round counter from scratch **without** re-prompting for player names. | `main()` in `plain_view.py` / `vampire_duel_plain.py` calls `duel.new_game()` / `reset_player()` inside the replay loop. |

---

## 2. Project Overview & Flow

- **Premise:** Two-player text-based duel between two *vampire spawns* fighting to ascend to *vampire lord*. Only one can ascend (or both are knocked out in a draw).
- **Startup Flow:**
  1. Display initial instructions (`Welcome Vampire Spawn! ...`).
  2. Prompt for `Player 1` and `Player 2` names.
  3. Announce `Let the duel between <p1> and <p2> begin!`.
  4. Enter the battle sequence loop while `outcome == "ongoing"`.
  5. When knocked out (`health <= 0`), display final status and winner (`Player 1 <name> wins! ...`, `Player 2 <name> wins! ...`, or `Draw! Nobody ascends to a Vampire Lord...`).
  6. Prompt `Would you like to Play Again?` / `Type (Y) to Play Again: `. Only exact `'Y'` restarts the duel with the same names; anything else exits cleanly.

---

## 3. Player Variables & Rest Mechanics

- **Health:** Starts at `100`. **Uncapped** (can exceed `100` via `Drain Life` or resting). Knocked out when `health <= 0`.
- **Energy:** Starts at `50`. **Capped at `50`**, **floored at `0`**.
  - A player with `energy > 0` may choose **any** move, even if `cost > current_energy`; energy is clamped to `0`.
  - A player with `energy == 0` is forced to skip their turn (`"E"` / `"Do nothing"`) without input until the next rest.
- **Night & Rest Cycle (`ROUNDS_PER_NIGHT = 3`):**
  - Every `3` completed rounds, if the duel is still `"ongoing"`, both fighters rest in their coffins and the 3-round counter resets to `0`.
  - **Full Rest (`energy > 0`):** `+25` health, `+20` energy (capped at `50`).
  - **Partial Rest (`energy == 0`):** `+20` health, `+13` energy (capped at `50`).

---

## 4. Move Table (Both Players)

| Key | Move Name | Damage to Opponent | Self Heal | Energy Cost | Notes |
| :---: | :--- | :---: | :---: | :---: | :--- |
| `A` | Dagger Slash | `10` | `0` | `6` | Basic attack |
| `B` | Vampiric Claws | `40` | `0` | `25` | Strong attack |
| `C` | Dodge: Bat Form | `0` | `0` | `10` | Negates opponent's incoming attack/drain |
| `D` | Drain Life | `6` | `10` | `13` | Deals 6 damage and heals self by 10 |
| `E` | Do nothing | `0` | `0` | `0` | No effect |

---

## 5. Architecture & File Layout

```text
prog3_game/
├── main.py                  # Unified CLI entry point (--view plain | tui)
├── engine.py                # Pure rules engine (Fighter, Move, Duel, RoundReport, RestReport)
├── plain_view.py            # View 1: PDF-compliant plain-text CLI interface
├── tui_view.py              # View 2: Full-screen curses Pokemon-style TUI
├── vampire_duel_plain.py    # Standalone procedural Python 3 CLI version (parallel lists)
├── context/                 # Authoritative specs, PDF, and Test Plan
│   ├── BSIT2-1 Project Specifications_FINALS.pdf
│   ├── FINALS - Test Plan.md
│   ├── FINALS - Test Plan.csv
│   ├── FINALS - Test Plan [TEMPLATE].xlsx
│   ├── master_compliance_blueprint.md
│   ├── agent_handoff.md
│   ├── build_spec.md
│   ├── docs_template_spec.md
│   ├── llm_code_generation_spec.md
│   ├── generation_guide.md
│   └── starter_prompt.md
└── README.md / CHANGELOG.md # Project documentation (per docs_template_spec.md)
```

---

## 6. Verification & Defense Checklist

Before submitting or merging any PR, confirm:
1. `python3 -m py_compile main.py engine.py plain_view.py tui_view.py vampire_duel_plain.py` exits with `0`.
2. `grep -rnE '\b(break|continue|pass|exit)\b' *.py` returns **only** comments (zero executable loop-control statements).
3. `grep -rnE '\b(print|input)\s*\(' engine.py` returns **0** results.
4. Plain-text view (`python3 main.py` / `python3 vampire_duel_plain.py`) matches `context/BSIT2-1 Project Specifications_FINALS.pdf` Sample Runs 1–4 and `context/FINALS - Test Plan.md` (Cases 1–31+).
5. TUI view (`python3 main.py --view tui`) launches cleanly in an `80x24`+ terminal and drives the exact same `engine.Duel` rules.
