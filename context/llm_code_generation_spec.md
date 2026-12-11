# LLM & AI Agent Output Guide (`llm_code_generation_spec.md`)

This document dictates the required output format and Git workflow for any LLM or AI Agent generating or modifying code, tests, or documentation in **Vampire Spawn Duel** (`prog3_game`).

---

## 1. Output & Coding Rules (Strict)

- **Raw Markdown Only:** Provide explanations and code blocks in clean Markdown.
- **File Paths:** Always state the exact target file path before any code block or edit.
- **No Truncation:** Never use `# ... existing code ...` placeholders when writing complete files.
- **Pure Condition-Driven Loops:** Never emit `break`, `continue`, `pass`, or `exit` in Python code. Use boolean flags and loop conditions instead.
- **Docstrings:** Every module, class, and public function/method must include a concise docstring explaining its purpose and contract.
- **Engine Purity:** Never import `curses`, `sys.exit`, or call `print()` / `input()` inside `engine.py`.

---

## 2. Standard Implementation Sequence

When implementing a new feature or fix:
1. **Engine Layer (`engine.py`):** Update constants, dataclasses, or `Duel` rules (if applicable).
2. **View Layer (`plain_view.py`, `tui_view.py`, `vampire_duel_plain.py`):** Wire UI/CLI presentation to engine reports.
3. **Unit Tests (`tests/`):** Add or update `unittest` cases covering combat, dodge, Drain Life KO recovery, rest mechanics, and replay.
4. **Documentation (`README.md`, `CHANGELOG.md`):** Update per `context/docs_template_spec.md`.

---

## 3. AI Agent Git Workflow

### Step 1: Create a New Branch
After initial repository setup on `main`, **never** commit feature or fix work directly to `main` or `master`.
- **Format:** `feature/<short-slug>` or `fix/<short-slug>`
- **Examples:** `feature/unit-tests`, `fix/plain-view-prompt-spacing`

### Step 2: Implement, Verify, and Document
Run the verification gate from `context/agent_handoff.md` §2 (`py_compile`, zero loop-control `grep`, `engine.py` purity `grep`, `unittest` if present) and update `CHANGELOG.md`.

### Step 3: Commit Changes
Stage and commit using a **Gitmoji + Conventional Commit** message:
- **Format:** `<gitmoji> <type>(<scope>): <short description>`
- **Examples:**
  - `:tada: chore(init): initialize repository with project context specifications`
  - `:sparkles: feat(engine): add round summary helper`
  - `:bug: fix(plain): match PDF Sample Run 4 prompt wording`
  - `:white_check_mark: test(engine): add unittest suite for Test Plan cases`
  - `:memo: docs(readme): add architecture and run instructions`

### Step 4: Push & Open Pull Request
```bash
git push -u origin <branch-name>
gh pr create --title "<type>(<scope>): <short description>" --body "..."
```

---

## 4. Compliance Verification Checklist

```markdown
### Compliance Verification
- [x] Python 3 standard library only (no external runtime deps)
- [x] Zero `break`, `continue`, `pass`, or `exit` statements in `*.py`
- [x] `engine.py` contains zero `print()` or `input()` calls
- [x] Plain-text output matches `BSIT2-1 Project Specifications_FINALS.pdf`
- [x] `py_compile` passes on all `.py` files
- [x] `CHANGELOG.md` updated per `docs_template_spec.md`
```
