# AGENTS.md — AI Town Port: TypeScript/Convex → Python + Raylib

## Project Overview

This workspace ports the **a16z-infra/ai-town** project (MIT license) from its original
TypeScript/Convex/PixiJS stack to a fully Python-native stack:

- **Backend**: Convex (TypeScript) → Python (FastAPI + SQLite/Postgres + async task engine)
- **Frontend**: React/PixiJS (TypeScript) → Python (Raylib via `raylib-py`)

The original source lives at: `./ai-town/` (read-only reference)
The Python port target lives at: `./ai-town-py/`

**Do not modify files inside `./ai-town/`. It is the reference only.**

---

## Original Stack (Source — READ ONLY)

| Layer | Original Technology | Location |
|---|---|---|
| Backend runtime | Convex (serverless TS functions) | `./ai-town/convex/` |
| Database | Convex built-in (NoSQL + vector search) | `./ai-town/convex/schema.ts` |
| Game engine | Custom tick-based engine | `./ai-town/convex/engine/` |
| AI agents | LLM + memory + conversation loop | `./ai-town/convex/agent/` |
| Frontend rendering | React + PixiJS | `./ai-town/src/` |
| Characters/map data | TypeScript data files | `./ai-town/data/` |
| HTTP endpoints | Convex HTTP actions | `./ai-town/convex/http.ts` |
| Cron/scheduling | Convex crons | `./ai-town/convex/crons.ts` |

---

## Target Stack (Destination — WRITE HERE)

| Layer | Target Technology |
|---|---|
| Backend runtime | FastAPI (async Python) |
| Database | SQLite (dev) / PostgreSQL (prod) via SQLAlchemy |
| Vector search | ChromaDB, pgvector or sqlite|
| Game engine | Custom Python async tick loop (asyncio) |
| AI agents | LangChain or direct OpenAI-compatible API calls |
| Frontend rendering | Raylib (`raylib-py` bindings) |
| Scheduling/crons | APScheduler or asyncio background tasks |
| Config/env | `python-dotenv` mirroring original `.env.local` keys |

---

## Porting Strategy

### Phase 1 — Frontend (Raylib)
Port in this order:
1. Map/tileset rendering (replaces PixiJS tile rendering in `src/components/`)
2. Character sprite rendering + animation loop (replaces PixiJS sprite sheets)
3. UI overlays (player info, conversation bubbles — replaces React UI in `src/`)
4. Input handling (mouse/keyboard for camera and interaction)

### Phase 2 — Backend Core (current focus)
Port in this order (leaf dependencies first):

1. `convex/schema.ts` → SQLAlchemy models (`ai-town-py/models/`)
2. `convex/util/` (constants, LLM config, math helpers) → `ai-town-py/util/`
3. `convex/engine/` (game tick, pathfinding, world state) → `ai-town-py/engine/`
4. `convex/agent/` (memory, conversation, activity loop) → `ai-town-py/agent/`
5. `data/` (characters, map data) → Python dataclasses or JSON loader in `ai-town-py/data/`
6. `convex/http.ts` + `convex/crons.ts` → FastAPI routes + APScheduler


---

## Key Architectural Mappings

### Convex → Python Equivalents

| Convex Concept | Python Equivalent |
|---|---|
| `query` function (reactive read) | FastAPI GET endpoint + optional SSE/WebSocket |
| `mutation` function (transactional write) | FastAPI POST/PATCH with SQLAlchemy session |
| `action` function (side effects, LLM calls) | FastAPI background task or Celery worker |
| `scheduler.runAfter()` | `asyncio.create_task()` with delay |
| Cron jobs (`crons.ts`) | APScheduler `AsyncIOScheduler` |
| Vector search (`ctx.vectorSearch`) | ChromaDB `.query()` or pgvector `<=>` operator |
| `useQuery` reactive hook (frontend) | Raylib game loop polling REST endpoints |

### World State Model
The core world state in `convex/world.ts` tracks:
- **Players**: position, activity, facing direction
- **Agents**: NPC state machine (wandering, talking, waiting)
- **Conversations**: participant list, message history, status
- **Memories**: embeddings + recency scores per agent

Map this 1:1 to SQLAlchemy models. All tick-driven mutations must go through
a single async game loop in `ai-town-py/engine/game_loop.py`.

---

## Analysis Artifacts

Before porting any module, generate and commit these files to `./analysis/`:

- `SCHEMA_MAP.md` — TypeScript schema fields mapped to Python model fields
- `ENGINE_FLOW.md` — Convex engine tick sequence translated to pseudocode
- `AGENT_LOOP.md` — Agent decision cycle: memory retrieval → LLM call → action
- `API_SURFACE.md` — All Convex HTTP endpoints mapped to FastAPI route signatures

Use bash tools to extract these from `./ai-town/convex/` before writing any Python.

---

## Conventions for the Python Port

- Use `async def` everywhere; the engine loop is fully async
- LLM calls must be non-blocking; use `httpx.AsyncClient` not `requests`
- All agent memory embeddings: 1536-dim (OpenAI) or 1024-dim (mxbai-embed-large via Ollama)
- Env var names must match original: `OPENAI_API_KEY`, `OLLAMA_HOST`, `OLLAMA_MODEL`, etc.
- Raylib game loop runs at fixed tick rate; backend state is polled each frame via REST or
  shared in-process if running single-process
- Tile maps from `data/gentle.js` must be converted to Python-readable JSON before use

---

## What NOT to Port

- Convex platform SDK internals (authentication, OCC, V8 runtime) — replace with Python equivalents
- Clerk auth (`convex/auth.config.ts`) — skip for now, add basic token auth if needed
- Replicate music generation (`convex/music.ts`) — defer to Phase 3
- Vercel/Fly.io deployment config — use Docker Compose for Python

---

## Reference Files (read these before touching each module)

| Before working on... | Read this first |
|---|---|
| Database models | `./ai-town/convex/schema.ts` |
| Game tick logic | `./ai-town/convex/engine/game.ts`, `historicalGame.ts` |
| NPC agent logic | `./ai-town/convex/agent/agentOperations.ts` |
| Memory system | `./ai-town/convex/agent/memory.ts` |
| Conversation system | `./ai-town/convex/agent/conversation.ts` |
| Map/world init | `./ai-town/convex/init.ts`, `./ai-town/data/gentle.js` |
| HTTP API surface | `./ai-town/convex/http.ts` |
| LLM integration | `./ai-town/convex/util/llm.ts` |
| Pathfinding | `./ai-town/convex/util/navigation.ts` |
| Raylib frontend | `./ai-town/src/components/`, `./ai-town/src/hooks/` |