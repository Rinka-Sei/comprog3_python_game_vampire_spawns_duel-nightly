# Adaptation & Pre-Submission Verification Guide (`generation_guide.md`)

This guide explains how to use the `context/` specification files with any LLM or AI Agent to extend, test, and verify **Vampire Spawn Duel** (`prog3_game`).

---

## 1. Context File Map

| File | Role |
|:-----|:-----|
| `context/master_compliance_blueprint.md` | **Source of Truth** — mechanics, architecture, and hard constraints. |
| `context/agent_handoff.md` | **Guard Rails** — pre-flight gate, grep verification gates, scope guard, rollback plan. |
| `context/build_spec.md` | **Runtime & Deps** — Python 3 stdlib rules and CLI commands. |
| `context/llm_code_generation_spec.md` | **Workflow** — coding rules, branch naming, gitmoji commits, PR template. |
| `context/docs_template_spec.md` | **Docs Contract** — `README.md` and `CHANGELOG.md` templates. |
| `context/BSIT2-1 Project Specifications_FINALS.pdf` | **Original Spec** — professor PDF with flowcharts and Sample Runs 1–4. |
| `context/FINALS - Test Plan.md` | **Test Matrix** — Checkpoints #1–#7 covering 31+ test scenarios. |

---

## 2. Pre-Submission Verification Checklist

Run these checks before every commit or defense submission:

```bash
# 1. Bytecode compile all Python files
python3 -m py_compile main.py engine.py plain_view.py tui_view.py vampire_duel_plain.py

# 2. Verify zero loop-control statements (only comments allowed)
grep -rnE '\b(break|continue|pass|exit)\b' *.py

# 3. Verify engine.py has zero I/O calls
grep -rnE '\b(print|input)\s*\(' engine.py
```

Manual / Test-Plan verification (`context/FINALS - Test Plan.md`):
1. **Checkpoint #1 (Game Start):** Instructions, player name prompts, initial `100 HP / 50 EN`, and 5 available moves display cleanly.
2. **Checkpoint #2 (Invalid Input):** Numbers, lowercase letters, move names, and empty Enter are rejected with `"Wrong Input. A, B, C, D, or E only."`.
3. **Checkpoint #3 (Draw & Replay Y):** Mutual KO triggers `"Draw! Nobody ascends to a Vampire Lord..."` before rest; `'Y'` resets stats and Night 1 without re-asking names.
4. **Checkpoint #4 (Drain Life 0-HP Edge Case & Win):** Dropping to `0 HP` then healing via `Drain Life` keeps the fighter alive; KO declares the opposite player winner.
5. **Checkpoint #5 (Single-Player Forced Skip & Exit N):** Only the `0 EN` player skips input; `'N'` exits cleanly.
6. **Checkpoint #6 (Mixed Partial/Full Rest):** `0 EN` gets `+20 HP / +13 EN` (health uncapped > 100); `>0 EN` gets `+25 HP / +20 EN` (energy capped at `50`).
7. **Checkpoint #7 (Move Effects in Isolation):** Attack vs Attack and Attack vs Dodge (`Bat Form`) match expected damage and energy costs.
