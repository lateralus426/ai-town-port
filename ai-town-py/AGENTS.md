# AGENTS.md — AI Town Python Port (WRITE TARGET)

## Purpose
This is the Python port of a16z-infra/ai-town. The original TypeScript/Convex source
lives at `../ai-town/` (read-only reference). Do not duplicate logic — always read the
source first, then implement here.

OpenSpec change proposals live at `../openspec/changes/`. Always check for an active
proposal before implementing a module. If one doesn't exist, create it first.

---

## Target Stack

| Layer | Technology |
|---|---|
| Backend runtime | FastAPI (async Python 3.11+) |
| Database | SQLite (dev) / PostgreSQL (prod) via SQLAlchemy async |
| Vector search | ChromaDB (local) or pgvector (prod) |
| Game loop | Pure `asyncio` tick engine (not Celery, not threads) |
| LLM calls | `httpx.AsyncClient` → OpenAI-compatible API (Ollama or OpenAI) |
| Embeddings | `httpx.AsyncClient` → Ollama `mxbai-embed-large` or OpenAI |
| Scheduling | `asyncio.create_task` with delay; APScheduler for cron-like jobs |
| Frontend | `raylib-py` (Python bindings for raylib 5.x) |
| Config | `python-dotenv`, same env var names as source |

---

## Project Structure

ai-town-py/
├── main.py # entrypoint: starts FastAPI + game loop + Raylib window
├── config.py # env vars, constants (mirrors convex/constants.ts)
├── models/ # SQLAlchemy ORM models (mirrors convex/schema.ts)
│ ├── world.py
│ ├── player.py
│ ├── agent.py
│ ├── conversation.py
│ └── memory.py
├── engine/ # game tick loop (mirrors convex/aiTown/)
│ ├── game_loop.py # AsyncIO tick runner, step batching
│ ├── player.py # tickPathfinding, tickPosition
│ ├── conversation.py # Conversation state machine
│ └── inputs.py # handleInput dispatcher
├── agent/ # AI agent layer (mirrors convex/agent/)
│ ├── memory.py # embed, store, retrieve memories
│ ├── conversation.py # prompt engineering: start/continue/leave
│ └── operations.py # agent decision cycle orchestration
├── util/ # utilities (mirrors convex/util/)
│ ├── llm.py # async OpenAI/Ollama client wrapper
│ ├── navigation.py # A* pathfinding, collision detection
│ └── geometry.py # vector math helpers
├── api/ # FastAPI routes (mirrors convex/http.ts + mutations)
│ ├── routes.py # all HTTP endpoints
│ └── schemas.py # Pydantic request/response models
├── data/ # static data (mirrors ai-town/data/)
│ ├── characters.py # character definitions as Python dataclasses
│ └── gentle.json # converted from gentle.js (run convert_map.py once)
└── renderer/ # Raylib frontend (mirrors src/)
├── game_board.py # main Raylib window, camera, tile rendering
├── player_sprite.py # sprite animation, facing direction
├── conversation_hud.py # speech bubbles, typing indicators
└── input_handler.py # keyboard/mouse → game inputs


---

## Critical Architecture Rules

### Async-First
- Every function that touches the DB, LLM, or network MUST be `async def`
- Use `await asyncio.sleep()` never `time.sleep()`
- Use `httpx.AsyncClient` never `requests`
- SQLAlchemy sessions must use `async with AsyncSession() as session`

### Game Loop (mirrors Convex step/tick model)
- **Tick rate**: 60 ticks/second (16.67ms per tick) — smooth player movement
- **Step rate**: 1 step/second — DB writes only happen here
- Each step:
  1. Load full world state from DB into memory (Python dataclasses, not ORM objects)
  2. Run ~60 ticks: `handle_input()` → `tick(now)`
  3. Write dirty state back to DB
- Tick order MUST be: `player.tick_pathfinding` → `player.tick_position` → `conversation.tick` → `agent.tick`
- The game loop runs as an `asyncio` background task, NOT in a thread

### Agent Operations
- `agent.tick()` detects conditions (proximity, conversation state) and calls `start_operation()`
- `start_operation()` schedules an `asyncio.create_task` for LLM calls (never blocks the tick)
- LLM task result is submitted back as an input via `handle_input()` on next step

### Memory System
- Embedding model: `mxbai-embed-large` via Ollama (1024-dim) or OpenAI `text-embedding-3-small` (1536-dim)
- After conversation: summarize with LLM → embed summary → store in ChromaDB with metadata
- Memory retrieval: embed "What do you think about {player_name}?" → top-3 cosine neighbors
- ChromaDB collection name: `agent_memories_{agent_id}`

### Conversation State Machine
States: `none` → `invited` → `walking_over` → `participating` → `left`
- Exactly 2 members per conversation (same constraint as source)
- One player is `leader` (initiates), one is `follower`
- Typing indicator must be tracked (prevents agents talking over each other)

### Raylib Frontend
- Raylib window runs on the **main thread** (required by raylib)
- Game loop runs as `asyncio` task; use `asyncio.run_coroutine_threadsafe` to bridge
- OR: run fully single-process with `asyncio` event loop on main thread + raylib callbacks
- Poll world state from FastAPI (`GET /api/world`) each frame, or use shared in-memory state if single-process
- Tile rendering: load `gentle.json` map → render layers in order (ground → objects → players)
- Sprite sheets from `../ai-town/data/spritesheets/` can be reused directly with raylib `LoadTexture`

---

## Data Model (Python ↔ TypeScript mapping)

| SQLAlchemy Model | Convex Table | Key Fields |
|---|---|---|
| `World` | `worlds` | id, map_id, active, engine_status |
| `Player` | `players` | id, world_id, name, description, x, y, facing, path_goal |
| `Agent` | `agents` | id, player_id, identity, plan, in_progress_op |
| `Conversation` | `conversations` | id, world_id, status, typing_player_id |
| `ConversationMember` | `conversationMembers` | id, conversation_id, player_id, status |
| `Message` | `messages` | id, conversation_id, author_id, text, created_at |
| `Memory` | `memories` | id, agent_id, type, description, importance, last_access_at |

Embeddings are stored in ChromaDB, not in SQLAlchemy. Link via `memory.id` as ChromaDB document id.

---

## API Contract (FastAPI routes — mirrors Convex functions)

| FastAPI Route | Convex Equivalent | Notes |
|---|---|---|
| `GET /api/world/{world_id}` | `query: getWorld` | Full world snapshot for renderer |
| `GET /api/players/{world_id}` | `query: listPlayers` | All players + positions |
| `POST /api/input/{world_id}` | `mutation: sendInput` | Human player inputs |
| `GET /api/conversations/{world_id}` | `query: listConversations` | Active conversations |
| `GET /api/messages/{conversation_id}` | `query: listMessages` | Conversation history |
| `POST /api/world/init` | `mutation: init` | Bootstrap world from characters.py + gentle.json |

All request/response bodies are Pydantic models defined in `api/schemas.py`.

---

## Environment Variables

Mirror the original exactly:

OPENAI_API_KEY=
OLLAMA_HOST=http://localhost:11434
OLLAMA_MODEL=llama3
OLLAMA_EMBEDDING_MODEL=mxbai-embed-large
DATABASE_URL=sqlite+aiosqlite:///./aitown.db
CHROMA_PATH=./chroma_db


---

## Porting Order (follow OpenSpec changes in `../openspec/changes/`)
1. `port-data-models` → `models/`
2. `port-util` → `util/`
3. `port-engine` → `engine/`
4. `port-agent-memory` → `agent/memory.py`
5. `port-agent-conversation` → `agent/conversation.py`
6. `port-agent-operations` → `agent/operations.py`
7. `port-http-api` → `api/`
8. `port-raylib-renderer` → `renderer/`
