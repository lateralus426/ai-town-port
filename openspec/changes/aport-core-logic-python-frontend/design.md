## Context

The AI-Town frontend is currently written in TypeScript with PixiJS for rendering. This design outlines the port to Python using Raylib, following the architecture and dependency report in `./graphify-out/` and referencing `./port.md` for implementation details.

Key constraints from AGENTS.md:
- Raylib window runs on the main thread, targeting 60 FPS
- World state is stubbed as static Python dicts during Phase 1
- Sprite sheets are reused from `./ai-town/data/spritesheets/`
- Map tiles require conversion via `util/convert_map.py`

## Goals / Non-Goals

**Goals:**
- Render the tiled map with correct Z-order (ground → decorations → players)
- Implement player sprite animation with proper facing direction
- Display static speech bubble above the player
- Camera follows the active player with WASD pan override
- Input handler moves the human player on screen

**Non-Goals:**
- Backend integration (Phase 2)
- Real-time multiplayer networking
- Dynamic conversation content (Phase 1 uses static text)

## Decisions

### 1. Module Structure
**Decision:** Create separate modules under `ai-town-py/renderer/` as specified in port.md.
- `main_window.py` - Raylib init and main loop
- `game_board.py` - Camera and tile rendering
- `player_sprite.py` - Sprite animation and facing
- `conversation_hud.py` - Speech bubbles
- `input_handler.py` - Keyboard/mouse input
- `assets.py` - Texture and map loading

**Rationale:** This mirrors the original TS component structure while staying idiomatic to Python.

### 2. State Management
**Decision:** Use static Python dictionaries for world state during Phase 1.
**Rationale:** No backend exists yet; this allows frontend development in isolation.

### 3. Camera Implementation
**Decision:** Use Raylib's `Camera2D` struct with `BeginMode2D/EndMode2D`.
**Rationale:** Native support for following player position and screen-space offsets.

### 4. Animation System
**Decision:** Track `frame_index`, `frame_time`, and `direction` to compute source rectangles for `DrawTextureRec`.
**Rationale:** Matches the logic in the original `Player.tsx` for frame selection.

### 5. Map Data Format
**Decision:** Convert `gentle.js` to `gentle.json` using the provided utility.
**Rationale:** JSON is easier to parse in Python and maintains compatibility with the Tiled export.

## Risks / Trade-offs

- [Sprite sheet format mismatch] → Verify PNG compatibility with Raylib's `LoadTexture`
- [Camera jitter] → Implement smoothing in camera follow logic
- [Performance drop with many tiles] → Use viewport culling to only render visible tiles