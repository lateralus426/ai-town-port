# AGENTS.md — AI Town Port: Workspace Root

---

# ⚠️ CRITICAL RULES — READ FIRST, ALWAYS FOLLOW

## RESPONSES
- Keep responses concise and to the point — unless the user explicitly asks for more detail
- Never explain what you are about to do — just do it

## PLANNING MODE
- Always ask clarifying questions before planning — never assume design, tech stack or features
- Use sub-agents to research specific aspects before presenting a plan
- Use sub-agents to review different aspects of the plan before presenting to the user
- Present the plan; wait for approval before any implementation

## CHANGE / EDIT MODE
- Never implement features yourself when possible — delegate to sub-agents
- Identify changes that can be implemented in parallel and use sub-agents accordingly
- Act as coordinator only when sub-agents are implementing
- After completing any feature (large or small), always run quality checks:
  ```bash
  cd ai-town-py && uv run ruff check src/
  cd ai-town-py && uv run mypy src/
  ```

## TESTING
- Always test after implementing — never assume changes work
- Use `pytest` via `uv run pytest` for all tests
- If no tests exist for a module yet, write them (TDD: Red → Green → Refactor)
- Never skip testing without explicit user approval

## SUB-AGENT USAGE
- Use sub-agents for all coding tasks — prefer specialised agents over general-purpose
- Use the best model for the task:
  - Complex coding / architecture → premium model
  - Documentation / analysis writing → mid-tier model
- Always pass the relevant section of this file and `port.md` as context to sub-agents

---

## Projects in This Workspace

| Folder | Purpose | Editable |
|---|---|---|
| `./ai-town/` | Original TypeScript/Convex/PixiJS source (a16z-infra/ai-town, MIT) | ❌ READ ONLY |
| `./ai-town-py/` | Python port target (FastAPI + asyncio + Raylib) | ✅ WRITE HERE |
| `./openspec/` | Spec-driven development contracts (OpenSpec) | ✅ WRITE HERE |
| `./analysis/` | Artifacts from source analysis (graphs, schema maps, notes) | ✅ WRITE HERE |

**Never modify files inside `./ai-town/`. Read it, never write it.**
All paths are relative to the workspace root — never use absolute paths.

---

## Port Overview

Porting **a16z-infra/ai-town** from TypeScript/Convex/PixiJS to Python.

- **Frontend**: React + PixiJS → `raylib` (Python CFFI bindings, `import pyray as rl`)
- **Backend**: Convex serverless functions → FastAPI + asyncio + SQLAlchemy
- **Vector DB**: Convex built-in vector search → ChromaDB (dev) / pgvector (prod)
- **AI agents**: Convex internalActions → asyncio background tasks + httpx LLM calls

---

## Current Focus: Phase 1 — Raylib Frontend

**Work only on the frontend renderer until Phase 1 is complete.**
Do not start backend porting (engine, agents, API) until explicitly instructed.

### Frontend Source Reference

The original frontend lives in `./ai-town/src/`. Read these before writing anything:

| Read This First | It Defines |
|---|---|
| `src/components/GameBoard.tsx` | Main canvas, camera pan, tile layer rendering order |
| `src/components/Player.tsx` | Sprite rendering, animation frame selection, facing direction |
| `src/components/Conversation.tsx` | Speech bubble position, typing indicator, message display |
| `src/hooks/useHistoricalTime.ts` | Game clock, interpolation between server ticks |
| `src/hooks/useQuery.ts` | How frontend polls/subscribes to world state |
| `data/gentle.js` | Tiled map JS module — tile layers, collision layer, object layer |
| `data/characters.ts` | Character definitions: name, description, sprite sheet reference |
| `src/App.tsx` | Top-level layout, viewport sizing |

### Frontend Target

All Raylib code goes in `./ai-town-py/src/renderer/`:

renderer/
├── main_window.py # Raylib window init, main render loop, FPS cap
├── game_board.py # Camera, tile layer rendering (ground → objects → players)
├── player_sprite.py # Sprite sheet loading, animation state, facing direction
├── conversation_hud.py # Speech bubbles, typing dots, message text
├── input_handler.py # Keyboard/mouse → movement inputs, camera pan
└── assets_manager.py # Asset loader: textures, tile sheets, sprite atlases


Module name is **`assets_manager.py`** — never `assets.py`.

### Raylib Python API (snake_case — no C-style names)

Always use `import pyray as rl`. Every call is snake_case:

| Goal | Call |
|---|---|
| Init window | `rl.init_window(width, height, title)` |
| Set FPS | `rl.set_target_fps(60)` |
| Begin frame | `rl.begin_drawing()` |
| Clear screen | `rl.clear_background(rl.RAYWHITE)` |
| Draw texture region | `rl.draw_texture_rec(tex, src_rect, pos, rl.WHITE)` |
| Camera 2D | `rl.Camera2D(offset, target, rotation, zoom)` |
| Enter camera mode | `rl.begin_mode_2d(camera)` / `rl.end_mode_2d()` |
| Keyboard input | `rl.is_key_down(rl.KEY_W)` |
| Load texture | `rl.load_texture(path)` |
| Unload texture | `rl.unload_texture(tex)` |
| Draw text | `rl.draw_text(text, x, y, size, color)` |
| Rounded rect | `rl.draw_rectangle_rounded(rect, roundness, segs, color)` |
| End frame | `rl.end_drawing()` |
| Close | `rl.close_window()` |
| Check close | `rl.window_should_close()` |
| Delta time | `rl.get_frame_time()` — never `time.sleep()` |

### Raylib Frontend Rules

- Raylib window **must run on the main thread** — never move it to a background thread
- Target **60 FPS** with `rl.set_target_fps(60)`
- Use `rl.Vector2`, `rl.Rectangle`, `rl.Color` structs — never plain tuples
- Textures must be loaded **after** `rl.init_window()` — crash otherwise
- Textures must be unloaded **before** `rl.close_window()`
- World state is **stubbed as static Python dicts** during Phase 1 — no backend needed yet
- Sprite sheets from `./ai-town/data/spritesheets/` are reused directly
- Camera follows the human player; support WASD pan override
- Render order: ground tiles → decoration tiles → conversation indicators → players → HUD

### Tilemap: gentle.js → gentle.json Conversion

`./ai-town/data/gentle.js` is a **JavaScript ES module** — it cannot be parsed as JSON directly.
Convert it once before writing any map code:

```bash
cd ai-town-py && uv run python util/convert_map.py
```

Output: `./ai-town-py/data/map/tilemap.json` with this shape:
```json
{
  "tiledim": 32,
  "screenxtiles": 45,
  "screenytiles": 32,
  "tilesetpath": "assets/spritesheets/gentle-obj.png",
  "layers": {
    "ground":      [[gid, ...], ...],
    "decorations": [[gid, ...], ...],
    "objects":     [[gid, ...], ...],
    "furniture1":  [[gid, ...], ...],
    "furniture2":  [[gid, ...], ...],
    "collisions":  [[0_or_1, ...], ...]
  }
}
```

If `util/convert_map.py` does not exist, the coder agent must create it first.

### GID Flip-Bit Decoding (required in `game_board.py`)

Tiled embeds flip flags in the high bits of each GID. Always decode before use:

```python
FLIP_H    = 0x80000000
FLIP_V    = 0x40000000
FLIP_D    = 0x20000000
GID_MASK  = 0x1FFFFFFF

raw = layer_value
flip_h = bool(raw & FLIP_H)
flip_v = bool(raw & FLIP_V)
gid    = raw & GID_MASK          # actual tile ID, 1-based; 0 = empty tile

# Source rect in gentle-obj.png:
col = (gid - 1) % (tileset_px_width // tiledim)
row = (gid - 1) // (tileset_px_width // tiledim)
src = rl.Rectangle(col * tiledim, row * tiledim, tiledim, tiledim)
# Apply flip_h by negating src.width in draw_texture_rec
```

### Asset Paths in Python Port

- All **texture assets** (sprite sheets, tilesets, animation PNGs) → `./ai-town-py/assets/`
- Animation JSON files → `./ai-town-py/data/animations/` (paths relative to their location)
- Tilemap JSON → `./ai-town-py/data/map/tilemap.json`
- Master tileset (`gentle-obj.png`) → `./ai-town-py/assets/spritesheets/`
- **No assets are generated at runtime** — all PNGs and JSON descriptors are pre-bundled

### Phase 1 Milestone Definition

Phase 1 is complete when all of the following pass:

- [ ] Tiled map renders correctly (all layers, correct Z-order)
- [ ] At least one character walks between two points with correct sprite animation
- [ ] Speech bubble appears above a character with static placeholder text
- [ ] Camera follows the active player
- [ ] Input handler moves the human player on screen
- [ ] `uv run pytest` passes with ≥ 80% coverage on `src/renderer/`
- [ ] `uv run ruff check src/` reports zero errors
- [ ] `uv run mypy src/` reports zero errors

---

## Phase 2 — Backend (starts after Phase 1 milestone)

Do not implement any of this during Phase 1. Listed here for context only.

1. `port-data-models` → SQLAlchemy models mirroring `convex/schema.ts`
2. `port-util` → `util/llm.py`, `util/navigation.py`, `util/geometry.py`
3. `port-engine` → asyncio tick loop mirroring `convex/aiTown/game.ts`
4. `port-agent-memory` → `agent/memory.py` (embed, store, retrieve)
5. `port-agent-conversation` → `agent/conversation.py` (prompt engineering)
6. `port-agent-operations` → `agent/operations.py` (decision cycle)
7. `port-http-api` → FastAPI routes connecting backend to Raylib renderer

---

## General Conventions (apply to all phases)

- Python 3.11+, all new files start with `from __future__ import annotations`
- All async code uses `async def` and `await`
- `httpx.AsyncClient` for all HTTP/LLM calls — never `requests`
- Env vars: `OPENAI_API_KEY`, `OLLAMA_HOST`, `OLLAMA_MODEL`, `OLLAMA_EMBEDDING_MODEL`
- Config loaded via `python-dotenv` in `config.py`
- Linting: `ruff` — Formatting: `black`
- Type-hint everything; `@dataclass` for in-memory game state, Pydantic for API schemas
- Package manager: **`uv`** — never call `pip` directly
  - Add dependency: `cd ai-town-py && uv add <package>`
  - Run script: `cd ai-town-py && uv run python ...`
  - Run tests: `cd ai-town-py && uv run pytest`

---

## Analysis Artifacts

Before implementing any module, write findings to `./analysis/`:

| Artifact | When to Create |
|---|---|
| `RENDERER_MAP.md` | Before Phase 1 — maps PixiJS components to Raylib equivalents |
| `SCHEMA_MAP.md` | Before Phase 2 data models — TS schema fields → SQLAlchemy fields |
| `ENGINE_FLOW.md` | Before Phase 2 engine — Convex tick sequence as Python pseudocode |
| `AGENT_LOOP.md` | Before Phase 2 agents — memory retrieval → LLM → action cycle |
| `API_SURFACE.md` | Before Phase 2 API — Convex functions → FastAPI route signatures |

---

## OpenSpec Workflow

1. Read `./AGENTS.md` at session start
2. For each module, check `./openspec/changes/` for an active proposal
3. If no proposal exists: create `proposal.md` + `tasks.md` in a new change folder,
   then **proceed immediately** — do not wait for human approval unless explicitly told to stop
4. If a proposal exists: implement per `tasks.md`
5. After completing: run `openspec archive <change-name>`