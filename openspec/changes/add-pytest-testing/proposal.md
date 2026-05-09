## Why

The current Raylib renderer implementation lacks comprehensive testing, leaving it vulnerable to regressions and making future refactoring risky. Adding pytest-based tests will ensure the renderer's correctness and maintainability as development continues.

## What Changes

- Integrate pytest into the Python project dependencies
- Create test suites for all renderer modules: assets, input, player sprites, HUD, game board, and main window
- Implement mock testing for Raylib dependencies where direct testing is impractical
- Add test coverage for core functionality: input handling, sprite animation, camera positioning, and map rendering

## Capabilities

### New Capabilities
- `renderer-test-suite`: A comprehensive pytest suite covering all renderer modules with unit, integration, and mock tests.

### Modified Capabilities
- No existing capabilities require modification; this adds testing infrastructure without changing functional requirements.

## Impact

- New test files under `ai-town-py/tests/renderer/`
- Updated `pyproject.toml` with pytest and mocking dependencies
- CI/CD integration for automated test execution
- Mock testing for Raylib functions to allow isolated unit testing