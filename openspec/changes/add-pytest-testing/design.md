## Context

The AI‑Town Raylib renderer (located in `ai-town-py/renderer/`) currently has no automated test suite. Without tests, any future changes risk breaking rendering logic, input handling, or animation. Adding a pytest‑based suite will provide regression safety and aid future refactoring.

## Goals / Non-Goals

**Goals:**
- Integrate `pytest` (and `pytest-mock`) into the project's dependencies.
- Provide unit and integration tests covering every renderer module.
- Use mocking for Raylib functions that cannot be executed in a headless CI environment.
- Achieve >80 % test coverage for the renderer package.

**Non-Goals:**
- End‑to‑end graphical validation (visual diff) – out of scope for Phase 1.
- Performance benchmarking – not required for functional testing.

## Decisions

1. **Testing framework** – Use `pytest` as the primary test runner because it is the de‑facto standard for Python and integrates well with CI pipelines.
2. **Mocking Raylib** – Import Raylib functions via a thin wrapper (`renderer/raylib_wrapper.py`) that can be monkey‑patched. Tests will replace real Raylib calls with no‑op mocks, allowing pure Python execution.
3. **Test layout** – Place tests under `ai-town-py/tests/renderer/` mirroring the module structure (`test_assets.py`, `test_input_handler.py`, etc.).
4. **Dependency management** – Add `pytest` and `pytest-mock` to the project using the existing `uv` environment (`uv add pytest pytest-mock`).
5. **Coverage** – Use `pytest-cov` to collect coverage metrics; the CI will enforce the 80 % threshold.

## Risks / Trade-offs

- **Raylib mocking complexity** – Some functions have side effects (e.g., drawing). We'll isolate them in a wrapper to keep mocking simple. *Mitigation*: limit the wrapper to a small set of functions needed for tests.
- **Maintenance overhead** – Tests need to be kept up‑to‑date with UI changes. *Mitigation*: keep tests focused on logic (state updates, coordinate calculations) rather than pixel‑perfect rendering.

## Migration Plan

1. Add testing dependencies via `uv`.
2. Create `renderer/raylib_wrapper.py` exposing the Raylib symbols used by the renderer.
3. Write test modules, using `pytest-mock` to stub wrapper functions.
4. Run `pytest --cov=ai-town-py/renderer` locally, verify coverage.
5. Commit changes and ensure CI runs the test suite.

## Open Questions

- Should we include a CI configuration file (e.g., GitHub Actions) now, or defer to later phases?
- Are there any existing test utilities in the repo that we can reuse for mocking?
