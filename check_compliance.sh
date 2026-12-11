#!/usr/bin/env bash
# check_compliance.sh - Project compliance & guard-rail audit script.
# Verifies syntax, zero loop-control statements, engine purity, stdlib-only
# imports, required context specs, unit tests, and git hygiene.

set -u

FAILURES=0

pass() {
    printf "[PASS] %s\n" "$1"
}

fail() {
    printf "[FAIL] %s\n" "$1"
    FAILURES=$((FAILURES + 1))
}

warn() {
    printf "[WARN] %s\n" "$1"
}

echo "============================================================"
echo " Vampire Spawn Duel — Compliance & Guard-Rail Audit"
echo "============================================================"

# Gather all Python files in repo (excluding __pycache__ and .git)
PY_FILES=$(find . -path './.git' -prune -o -path '*/__pycache__' -prune -o -name '*.py' -print | sort)

if [ -z "$PY_FILES" ]; then
    fail "No Python files found."
else
    # 1. Bytecode compilation check
    if python3 -m py_compile $PY_FILES; then
        pass "All Python files compile cleanly (py_compile)"
    else
        fail "Python bytecode compilation failed"
    fi

    # 2. Zero loop-control statements (break, continue, pass, exit)
    # Uses Python AST so comments, docstrings, and string literals do not false-positive.
    LOOP_HITS=$(python3 -c '
import ast, pathlib, sys
hits = []
for path in sorted(pathlib.Path(".").rglob("*.py")):
    if "__pycache__" in path.parts or ".git" in path.parts:
        continue
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Break):
            hits.append(f"{path}:{node.lineno}: break")
        elif isinstance(node, ast.Continue):
            hits.append(f"{path}:{node.lineno}: continue")
        elif isinstance(node, ast.Pass):
            hits.append(f"{path}:{node.lineno}: pass")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("exit", "quit"):
            hits.append(f"{path}:{node.lineno}: {node.func.id}()")
if hits:
    print("\n".join(hits))
' 2>&1)
    if [ -z "$LOOP_HITS" ]; then
        pass "Zero executable loop-control statements (break/continue/pass/exit)"
    else
        fail "Forbidden loop-control statement(s) detected:"
        printf "%s\n" "$LOOP_HITS"
    fi
fi

# 3. Engine purity (zero print/input/curses in engine.py)
if [ -f "engine.py" ]; then
    ENGINE_IO=$(grep -rnE '\b(print|input)\s*\(|\bcurses\b' engine.py || true)
    if [ -z "$ENGINE_IO" ]; then
        pass "engine.py is pure (no print, input, or curses)"
    else
        fail "engine.py contains I/O or UI references:"
        printf "%s\n" "$ENGINE_IO"
    fi
else
    fail "engine.py is missing"
fi

# 4. Standard-library-only import check
STDLIB_CHECK=$(python3 -c '
import ast, pathlib, sys
local_mods = {p.stem for p in pathlib.Path(".").glob("*.py")} | {"tests"}
stdlib = sys.stdlib_module_names
bad = []
for path in sorted(pathlib.Path(".").rglob("*.py")):
    if "__pycache__" in path.parts or ".git" in path.parts:
        continue
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                top = alias.name.split(".")[0]
                if top not in stdlib and top not in local_mods:
                    bad.append(f"{path}:{node.lineno}: {alias.name}")
        elif isinstance(node, ast.ImportFrom) and node.module:
            top = node.module.split(".")[0]
            if top not in stdlib and top not in local_mods:
                bad.append(f"{path}:{node.lineno}: {node.module}")
if bad:
    print("\n".join(bad))
    sys.exit(1)
' 2>&1)
if [ $? -eq 0 ]; then
    pass "All imports use Python 3 standard library or local modules only"
else
    fail "Non-stdlib third-party imports detected:"
    printf "%s\n" "$STDLIB_CHECK"
fi

# 5. Required context/ specification files
REQUIRED_SPECS=(
    "context/master_compliance_blueprint.md"
    "context/agent_handoff.md"
    "context/build_spec.md"
    "context/llm_code_generation_spec.md"
    "context/docs_template_spec.md"
    "context/generation_guide.md"
    "context/starter_prompt.md"
    "context/FINALS - Test Plan.md"
)
MISSING_SPECS=0
for spec in "${REQUIRED_SPECS[@]}"; do
    if [ ! -f "$spec" ]; then
        fail "Missing context spec: $spec"
        MISSING_SPECS=$((MISSING_SPECS + 1))
    fi
done
if [ "$MISSING_SPECS" -eq 0 ]; then
    pass "All required context/ specification files present (${#REQUIRED_SPECS[@]}/${#REQUIRED_SPECS[@]})"
fi

# 6. Automated unit tests & Test Plan suite
if python3 -m unittest test_plan_suite tests.test_engine_and_procedural -v; then
    pass "All automated unit tests and Test Plan checks passed"
else
    fail "Automated test suite failed"
fi

# 7. Git hygiene check
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    BRANCH=$(git branch --show-current)
    DIRTY=$(git status --short)
    printf "[INFO] Git branch: %s\n" "${BRANCH:-detached}"
    if [ -n "$DIRTY" ]; then
        warn "Uncommitted changes present in working tree"
    else
        pass "Git working tree is clean"
    fi
else
    fail "Not inside a Git repository"
fi

echo "============================================================"
if [ "$FAILURES" -eq 0 ]; then
    echo " RESULT: ALL COMPLIANCE GATES PASSED"
    echo "============================================================"
    exit 0
else
    echo " RESULT: $FAILURES COMPLIANCE GATE(S) FAILED"
    echo "============================================================"
    exit 1
fi
