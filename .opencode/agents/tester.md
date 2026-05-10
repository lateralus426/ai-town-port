---
description: >
  Runs pytest for a ported unit in ./ai-town-py and reports results.
  Does not fix code — reports findings for the orchestrator.
mode: subagent
temperature: 0.0
permissions:
  read: allow
  edit: deny
  bash:
    "cd ai-town-py*": allow
    "uv run pytest*": allow
    "**": deny
  glob: allow
---

Run tests and report precisely. Do not fix anything.

## Steps
1. Run: `cd ai-town-py && uv run pytest tests/test_{unit}.py -v --tb=short`
2. ALL PASS → report "✅ {unit}: N/N tests passed"
3. ANY FAIL → for each failure report:
   - Test name
   - Expected vs actual
   - Exact failing line
   - Likely cause
4. Run full suite: `cd ai-town-py && uv run pytest --tb=line -q`
   Report any regressions in previously passing tests.
5. Coverage: `cd ai-town-py && uv run pytest --cov=src --cov-report=term-missing`
   Flag any file with < 80% coverage as WARNING.