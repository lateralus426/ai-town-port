# AGENTS.md — AI Town Port: Workspace Root

## Projects in This Workspace

| Folder | Purpose | Editable |
|---|---|---|
| `./ai-town/` | Original TypeScript/Convex/PixiJS source (a16z-infra/ai-town, MIT) | ❌ READ ONLY |
| `./ai-town-py/` | Python port target (FastAPI + asyncio + Raylib) | ✅ WRITE HERE |
| `./openspec/` | Spec-driven development contracts (OpenSpec) | ✅ WRITE HERE |
| `./analysis/` | Artifacts from source analysis (graphs, schema maps, notes) | ✅ WRITE HERE |

**Never modify files inside `./ai-town/`. Always read it, never write it.**
Always check `./openspec/changes/` for an active proposal before implementing anything.
If no proposal exists for a module, create one first and wait for approval.

---

## Port Overview

Porting **a16z-infra/ai-town** from TypeScript/Convex/PixiJS to Python.

- **Frontend**: React + PixiJS → `raylib` (Raylib 5.x Python bindings)
- **Backend**: Convex serverless functions → FastAPI + asyncio + SQLAlchemy
- **Vector DB**: Convex built-in vector search → ChromaDB (dev) / pgvector (prod)
- **AI agents**: Convex internalActions → asyncio background tasks + httpx LLM calls

---

## Current Focus: Phase 1 — Raylib Frontend

**Work only on the frontend renderer until Phase 1 is complete.**
Do not start backend porting (engine, agents, API) until explicitly instructed.

### Frontend Source Reference
The original frontend lives in `./ai-town/src/`. Key files to read before writing anything:

| Read This First | It Defines |
|---|---|
| `src/components/GameBoard.tsx` | Main canvas, camera pan, tile layer rendering order |
| `src/components/Player.tsx` | Sprite rendering, animation frame selection, facing direction |
| `src/components/Conversation.tsx` | Speech bubble position, typing indicator, message display |
| `src/hooks/useHistoricalTime.ts` | Game clock, interpolation between server ticks |
| `src/hooks/useQuery.ts` | How frontend polls/subscribes to world state |
| `ai-town/public/assets/tilemap.json` | Tiled map JSON — tile layers, collision layer, object layer |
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


### Raylib Frontend Rules
- Raylib window **must run on the main thread** — never move it to a background thread
- Target **60 FPS** render loop with `SetTargetFPS(60)`
- World state is **stubbed as static Python dicts** during Phase 1 — no backend needed yet
- Sprite sheets from `./ai-town/data/spritesheets/` are reused directly via `LoadTexture()`
- Map tiles from `./ai-town/public/assets/tilemap.json` must be converted once:
  run `python util/convert_map.py` → outputs `./ai-town-py/data/tilemap.json`
- Camera follows the human player; support WASD pan override
- Render order: ground tiles → decoration tiles → conversation indicators → players → HUD

### Asset Paths in Python Port
- All **texture assets** (sprite sheets, tilesets, animation PNGs) are stored in `./ai-town-py/assets/`
- Animation JSON files (e.g., `windmill.json`, `gentlewaterfall.json`) reference spritesheets via `meta.image` paths relative to their location in `./ai-town-py/data/animations/`
- The **tilemap.json** in `./ai-town-py/data/map/` contains GIDs that resolve to sub‑rectangles of the master tileset (`gentle‑obj.png`), which must be copied to `./ai-town-py/assets/spritesheets/`
- **No assets are generated at runtime** – all PNG files and JSON descriptors are pre‑bundled in the repository

### Tilemap Value Mapping and TypeScript Reference
- **GIDs in `tilemap.json`** are numeric tile IDs that reference sub‑rectangles within the master tileset (`gentle‑obj.png`). Each GID can contain flip flags (horizontal/vertical/diagonal) in the high bits.

`./ai-town/data/gentle.js` used from `./ai-town/public/assets/tilemap.json` to read walues in  is a JavaScript ES module — it cannot be parsed

as JSON directly. The conversion script strips the JS wrapper:

  cd ai-town-py && uv run python util/convert_map.py

Expected output: `./ai-town-py/data/map/tilemap.json` with shape:
{
  "tiledim": 32,
  "screenxtiles": 45,
  "screenytiles": 32,
  "tilesetpath": "assets/spritesheets/gentle-obj.png",
  "layers": {
    "ground":       [[gid, ...], ...],   // 45×32 rows of ints
    "decorations":  [[gid, ...], ...],
    "objects":      [[gid, ...], ...],
    "furniture1":   [[gid, ...], ...],
    "furniture2":   [[gid, ...], ...],
    "collisions":   [[bool, ...], ...]   // 1 = blocked
  }
}

If the script does not exist yet, the coder agent must create it first.
- **Tileset constants** (`ai-town/data/gentle.js`) define tile dimensions (`tiledim: 32`), map dimensions (`screenxtiles: 45`, `screenytiles: 32`), and the tileset path (`tilesetpath: "/ai-town/assets/gentle-obj.png"`).
- **TypeScript code** (`ai-town/src/components/PixiStaticMap.tsx`, `ai-town/src/components/GameBoard.tsx`) uses these constants to calculate source rectangles: `col = (gid-1) % (tilesetpxw/tiledim)`, `row = Math.floor((gid-1) / (tilesetpxw/tiledim))`.
- **Raylib port** (`ai-town-py/src/renderer/game_board.py`) replicates this logic to draw tiles from `gentle‑obj.png` using the same GID→rectangle mapping.
- **Object layers** in `tilemap.json` reference tile IDs and use `type`/custom properties to trigger animations (e.g., `"type": "windmill"` → load `windmill.json`).

### GID flip-bit decoding (required in game_board.py)

FLIPPED_HORIZONTALLY_FLAG = 0x80000000
FLIPPED_VERTICALLY_FLAG   = 0x40000000
FLIPPED_DIAGONALLY_FLAG   = 0x20000000
GID_MASK                  = 0x1FFFFFFF

raw_gid = layer_value
flip_h = bool(raw_gid & FLIPPED_HORIZONTALLY_FLAG)
flip_v = bool(raw_gid & FLIPPED_VERTICALLY_FLAG)
gid    = raw_gid & GID_MASK   # actual tile ID (1-based, 0 = empty)

# Source rect in gentle-obj.png:
col = (gid - 1) % (tileset_px_width // tiledim)
row = (gid - 1) // (tileset_px_width // tiledim)
src = rl.Rectangle(col * tiledim, row * tiledim, tiledim, tiledim)
# Apply flip_h by negating src.width in draw_texture_rec

### Phase 1 Milestone Definition
Phase 1 is complete when:
- [ ] Tiled map renders correctly (all layers, correct Z-order)
- [ ] At least one character walks between two points with correct sprite animation
- [ ] Speech bubble appears above a character with static placeholder text
- [ ] Camera follows the active player
- [ ] Input handler moves the human player on screen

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

- Python 3.11+, all async code uses `async def` and `await`
- `httpx.AsyncClient` for all HTTP/LLM calls — never `requests`
- Env vars mirror originals: `OPENAI_API_KEY`, `OLLAMA_HOST`, `OLLAMA_MODEL`, `OLLAMA_EMBEDDING_MODEL`
- Config loaded via `python-dotenv` in `config.py`
- Use `ruff` for linting, `black` for formatting
- Type-hint everything — use `dataclasses` for in-memory game state, Pydantic for API schemas

---

## Analysis Artifacts

Before implementing any module, Pi must write findings to `./analysis/`:

| Artifact | When to Create |
|---|---|
| `RENDERER_MAP.md` | Before starting Phase 1 — maps PixiJS components to Raylib equivalents |
| `SCHEMA_MAP.md` | Before Phase 2 data models — TS schema fields → SQLAlchemy fields |
| `ENGINE_FLOW.md` | Before Phase 2 engine — Convex tick sequence as Python pseudocode |
| `AGENT_LOOP.md` | Before Phase 2 agents — memory retrieval → LLM → action cycle |
| `API_SURFACE.md` | Before Phase 2 API — Convex functions → FastAPI route signatures |

---

## OpenSpec Workflow

1. Read `./AGENTS.md` at session start
2. For each module: check `./openspec/changes/` for an active proposal
3. If no proposal exists: create `proposal.md` + `tasks.md` in a new change folder, proceed immediately
4. If proposal is approved: implement per `tasks.md`, then run `openspec archive <change-name>`
5. Never write implementation code without an approved OpenSpec proposal