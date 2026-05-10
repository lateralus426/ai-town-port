# Project Source Code and Asset Links

## Source Code

- **Frontend (TypeScript / React / PixiJS)**
  - `ai-town/src/` – Main application source
    - `App.tsx` – Root component
    - `main.tsx` – Entry point
    - `components/` – UI components (e.g., `Player.tsx`, `Game.tsx`)
    - `hooks/` – Custom React hooks
    - `editor/` – Editor utilities
    - `graphify-out/` – Graphify output (generated)
  - `ai-town/util/` – Utility functions used by the frontend
  - `ai-town/data/`
    - `characters.ts` – Character definitions
    - `gentle.js` – Map configuration constants
    - `convertMap.js` – Script that converts the Tiled map to a JS module
    - `animations/` – JSON animation descriptors (e.g., `windmill.json`, `gentlesplash.json`)
    - `spritesheets/` – TypeScript modules that export paths to PNG sprite sheets (e.g., `f3.ts`, `player.ts`)

- **Backend (Convex)**
  - `ai-town/convex/` – Convex serverless functions and schema
    - `world.ts`, `schema.ts`, `messages.ts`, etc.
  - `ai-town/convex/_generated/` – Auto‑generated TypeScript definitions for Convex APIs

- **Python Port (Raylib Frontend)**
  - `ai-town-py/src/renderer/`
    - `main_window.py` – Raylib window initialization and main loop
    - `game_board.py` – Camera and tile‑layer rendering
    - `player_sprite.py` – Sprite sheet loading and animation handling
    - `conversation_hud.py` – Speech bubbles and typing indicator
    - `input_handler.py` – Keyboard / mouse input handling
    - `assets_manager.py` – Asset loading utilities
  - `ai-town-py/data/`
    - `map/` – Converted map JSON (`gentle.json`)
    - `animations/` – Copied animation JSON files
    - `spritesheets/` – PNG sprite sheets used by Raylib
  - `ai-town-py/main.py` – Entry point for the Python application

## Assets

- **Tilemap**
  - `ai-town/public/assets/tilemap.json` – Exported Tiled map data (raw tile IDs, layers, object placements)

- **Spritesheets (PNG images)**
  - `ai-town/data/spritesheets/` – Original PNG assets referenced by the TypeScript code
    - `f1.png`, `f2.png`, `f3.png`, `f4.png`, `f5.png`, `f6.png`, `f7.png`, `f8.png`
    - `p1.png`, `p2.png`, `p3.png`
    - `player.png`
  - `ai-town-py/assets/spritesheets/` – Same PNG files copied for the Raylib renderer

- **Animation Descriptors**
  - `ai-town/data/animations/`
    - `windmill.json`
    - `gentlesplash.json`
    - `campfire.json`
    - `gentlesparkle.json`
    - `gentlewaterfall.json`

- **Fonts & UI Assets**
  - `ai-town/public/assets/fonts/` – Font files used by the web UI
  - `ai-town/public/assets/spritesheets/` – Additional UI sprite sheets

- **Other Media**
  - `ai-town/assets/` – Miscellaneous assets (e.g., background images, icons)

## Scripts & Tools

- `ai-town/data/convertMap.js` – Node script that converts the Tiled map into a TypeScript module for the frontend.
- `ai-town-py/util/convert_map.py` – Python counterpart that produces `gentle.json` for the Raylib port.

---

All paths are relative to the repository root (`/home/nan/projects/ai-town-port`). Feel free to navigate the directories for more detailed files.
# Project Source Code and Asset Links

## Source Code

- **Frontend (TypeScript / React / PixiJS)**
  - `ai-town/src/` – Main application source
    - `App.tsx` – Root component
    - `main.tsx` – Entry point
    - `components/` – UI components (e.g., `Player.tsx`, `Game.tsx`)
    - `hooks/` – Custom React hooks
    - `editor/` – Editor utilities
    - `graphify-out/` – Graphify output (generated)
  - `ai-town/util/` – Utility functions used by the frontend
  - `ai-town/data/`
    - `characters.ts` – Character definitions
    - `gentle.js` – Map configuration constants
    - `convertMap.js` – Script that converts the Tiled map to a JS module
    - `animations/` – JSON animation descriptors (e.g., `windmill.json`, `gentlesplash.json`)
    - `spritesheets/` – TypeScript modules that export paths to PNG sprite sheets (e.g., `f3.ts`, `player.ts`)

- **Backend (Convex)**
  - `ai-town/convex/` – Convex serverless functions and schema
    - `world.ts`, `schema.ts`, `messages.ts`, etc.
  - `ai-town/convex/_generated/` – Auto‑generated TypeScript definitions for Convex APIs

- **Python Port (Raylib Frontend)**
  - `ai-town-py/src/renderer/`
    - `main_window.py` – Raylib window initialization and main loop
    - `game_board.py` – Camera and tile‑layer rendering
    - `player_sprite.py` – Sprite sheet loading and animation handling
    - `conversation_hud.py` – Speech bubbles and typing indicator
    - `input_handler.py` – Keyboard / mouse input handling
    - `assets_manager.py` – Asset loading utilities
  - `ai-town-py/data/`
    - `map/` – Converted map JSON (`gentle.json`)
    - `animations/` – Copied animation JSON files
    - `spritesheets/` – PNG sprite sheets used by Raylib
  - `ai-town-py/main.py` – Entry point for the Python application

## Assets

- **Tilemap**
  - `ai-town/public/assets/tilemap.json` – Exported Tiled map data (raw tile IDs, layers, object placements)

- **Spritesheets (PNG images)**
  - `ai-town/data/spritesheets/` – Original PNG assets referenced by the TypeScript code
    - `f1.png`, `f2.png`, `f3.png`, `f4.png`, `f5.png`, `f6.png`, `f7.png`, `f8.png`
    - `p1.png`, `p2.png`, `p3.png`
    - `player.png`
  - `ai-town-py/assets/spritesheets/` – Same PNG files copied for the Raylib renderer

- **Animation Descriptors**
  - `ai-town/data/animations/`
    - `windmill.json`
    - `gentlesplash.json`
    - `campfire.json`
    - `gentlesparkle.json`
    - `gentlewaterfall.json`

- **Fonts & UI Assets**
  - `ai-town/public/assets/fonts/` – Font files used by the web UI
  - `ai-town/public/assets/spritesheets/` – Additional UI sprite sheets

- **Other Media**
  - `ai-town/assets/` – Miscellaneous assets (e.g., background images, icons)

## Scripts & Tools

- `ai-town/data/convertMap.js` – Node script that converts the Tiled map into a TypeScript module for the frontend.
- `ai-town-py/util/convert_map.py` – Python counterpart that produces `gentle.json` for the Raylib port.

---

All paths are relative to the repository root (`/home/nan/projects/ai-town-port`). Feel free to navigate the directories for more detailed files.
