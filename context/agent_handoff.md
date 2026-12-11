# agent_handoff.md

**Version:** 1.0
**Last updated:** 2026-12-12
**Target repo:** `prog3_game` — Vampire Spawn Duel (BSIT2-1 Programming Project FINALS)

---

## 0. MANDATORY PRE-FLIGHT GATE

**You MUST complete this gate before you write, edit, or delete any file. No exceptions.**

### 0.1 — Required reading (in this exact order)

Read every `.md` file in `context/` at the repo root before making code changes:

| Order | File | Why it matters |
|:------|:-----|:---------------|
| 1 | `context/master_compliance_blueprint.md` | Authoritative source of truth. Violating loop-control or game-rule constraints = deductions / 0%. |
| 2 | `context/agent_handoff.md` | Guard rails, verification gates, scope creep guard, and rollback plan. |
| 3 | `context/build_spec.md` | Python 3 runtime & standard-library-only dependency constraints. |
| 4 | `context/llm_code_generation_spec.md` | Output formatting, branch/commit/PR workflow, and compliance checklist. |
| 5 | `context/docs_template_spec.md` | `README.md` and `CHANGELOG.md` format contract. |
| 6 | `context/generation_guide.md` | Pre-submission verification and test-plan execution guide. |
| 7 | `context/starter_prompt.md` | Baseline project prompt (context only). |
| 8 | `context/FINALS - Test Plan.md` | Test cases (Checkpoints #1–#7) used to verify plain-text and engine behavior. |

**If any file above is missing from the repo, STOP and report the missing file to the user. Do not proceed.**

### 0.2 — Acknowledgment checklist (paste into your first response when starting a task)

```markdown
## Pre-Flight Acknowledgment

- [x] context/master_compliance_blueprint.md — Top-priority rule: __________
- [x] context/agent_handoff.md               — Top-priority guard rail: __________
- [x] context/build_spec.md                  — Runtime & allowed deps: __________
- [x] context/llm_code_generation_spec.md    — Branch & commit format: __________
- [x] context/docs_template_spec.md          — Required CHANGELOG format: __________
- [x] context/generation_guide.md            — Pre-submission check: __________
- [x] context/starter_prompt.md              — Architecture scope: __________
- [x] context/FINALS - Test Plan.md          — Test checkpoints: __________
```

---

## 1. Hard Constraints (Guard Rails — Violating Any = Project Deduction / 0%)

These are lifted from `context/master_compliance_blueprint.md` §1 and `context/BSIT2-1 Project Specifications_FINALS.pdf`. Treat them as merge-blocking.

| # | Constraint | How to verify |
|:--|:-----------|:--------------|
| 1 | Zero `break`, `continue`, `pass`, or `exit` statements in any `.py` file | `grep -rnE '\b(break|continue|pass|exit)\b' *.py` → 0 code matches |
| 2 | Zero third-party runtime dependencies (Python 3 stdlib only; `windows-curses` optional on Windows TUI) | Inspect imports across `*.py` → stdlib only |
| 3 | Zero `print()` or `input()` inside `engine.py` | `grep -rnE '\b(print|input)\s*\(' engine.py` → 0 results |
| 4 | Strict uppercase move validation (`A`, `B`, `C`, `D`, `E` only) | Test lowercase/numbers/empty input in `plain_view.py` & `vampire_duel_plain.py` |
| 5 | Post-combat KO check runs after all damage/heal updates and before 3-round rest | Verify `engine.py` `play_round()` + `outcome()` order |
| 6 | Energy clamped `[0, 50]`; Health uncapped above `100` | Verify `engine.py` & `vampire_duel_plain.py` constants/clamping |
| 7 | `context/BSIT2-1 Project Specifications_FINALS.pdf` and `FINALS - Test Plan.*` are read-only | `git diff -- context/` (do not alter professor PDF/test-plan templates) |

---

## 2. Verification Gate (Run Before Every Commit / PR)

Run this block and confirm every check passes:

```bash
# 1. Bytecode compile check (all Python files)
python3 -m py_compile main.py engine.py plain_view.py tui_view.py vampire_duel_plain.py

# 2. Zero loop-control statements (must show no executable lines)
grep -rnE '\b(break|continue|pass|exit)\b' *.py

# 3. Engine remains pure (no I/O)
grep -rnE '\b(print|input)\s*\(' engine.py

# 4. Git status clean of untracked artifacts (__pycache__, *.pyc)
git status
```

**If any check fails, STOP. Do not open a PR. Report the failure to the user with the exact command output.**

---

## 3. Commit & PR Workflow

Per `context/llm_code_generation_spec.md` §3:

- **Branch naming:** `feature/<short-slug>` or `fix/<short-slug>` (e.g., `feature/unit-tests`, `fix/drain-life-dodge-edge-case`).
- **Commit message format:** `<gitmoji> <type>(<scope>): <short description>`
  - `:sparkles: feat(engine): ...`
  - `:bug: fix(plain): ...`
  - `:lipstick: style(tui): ...`
  - `:white_check_mark: test(engine): ...`
  - `:memo: docs(changelog): ...`
- **Do NOT:**
  - Merge any PR yourself.
  - Push directly to `main` or `master` for feature/fix work (only initial repo setup lands on `main`).
  - Commit `__pycache__/` or `.pyc` files.
  - Use `git commit -m` without the gitmoji prefix.

---

## 4. Scope Creep Guard

- Keep `engine.py` decoupled from all I/O and presentation.
- Keep `plain_view.py` and `vampire_duel_plain.py` strictly aligned with the PDF sample runs (`BSIT2-1 Project Specifications_FINALS.pdf` pp. 8–42).
- Do not add external packages (`rich`, `textual`, `pygame`, `pytest` as a hard requirement when `unittest` works with stdlib, etc.).
- Do not modify `context/BSIT2-1 Project Specifications_FINALS.pdf` or `context/FINALS - Test Plan [TEMPLATE].xlsx`.

---

## 5. Rollback Plan

If `py_compile` or test-plan checks fail after a change:

1. `git stash` or `git checkout main`
2. `git branch -D <branch-name>`
3. Do NOT retry blindly.
4. Report to the user with the exact traceback/output, offending file(s), and suggested fix.

---

## 6. What the Agent Cannot Fully Verify Alone

- **TUI Visual Rendering (`tui_view.py`):** Requires an interactive `80x24`+ terminal and human inspection of curses colors, animations, and key handling.
- **Full Manual Defense Walkthrough:** The user must run `FINALS - Test Plan.md` during defense/grading.
