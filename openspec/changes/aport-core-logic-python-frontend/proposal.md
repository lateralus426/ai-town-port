## Why

The current AI‑Town frontend is built in React + PixiJS, which is efficient for web environments but unsuitable for a standalone Python desktop client. Porting the frontend to Python using Raylib allows us to deliver a native desktop experience, leveraging the existing game logic in a more accessible language for rapid prototyping and future cross‑platform development.

## What Changes

- Introduce a new Raylib‑based renderer that replaces PixiJS.
- Re‑implement core rendering modules: map tiles, player and NPC sprites, camera, and UI overlays.
- Persist the existing game state schema and logic in Python, keeping full compatibility with the TypeScript engine.
- Add a static‑world stub for Phase 1, removing runtime dependencies on Convex.

## Capabilities

### New Capabilities
- `frontend-raylib-renderer`: A Raylib implementation of the AI‑Town game board, including map, sprite animation, camera control, and UI overlays.

### Modified Capabilities
- `frontend`: The existing web‑based rendering capability changes to a Python‑based alternative. The high‑level behavior remains the same, but the underlying implementation, interfaces, and runtime expectations are updated accordingly.

## Impact

- New Python modules under `ai-town-py/renderer/`.
- Updated build scripts to compile Raylib and run the Python entry point.
- Deprecation of PixiJS assets (except for sprite sheets) for this phase.
- No changes to backend APIs; the frontend will operate in isolation during Phase 1.

The change is scoped to frontend logic only and does not touch the backend services or data models.
