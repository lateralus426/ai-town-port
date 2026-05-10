# Porting Frontend from TypeScript (PixiJS) to Python (Raylib)

## 1️⃣ Overview of the Existing Frontend (`src/`)

| Directory / File | Purpose in the TS frontend | Key Concepts |
|------------------|----------------------------|--------------|
| `src/main.tsx` | Entry point – mounts `<App />` into the DOM | React root, global providers |
| `src/App.tsx` | Top‑level layout, viewport sizing, global UI (toasts, debug panels) | Layout container |
| `src/components/` | UI components that render the game | |
| • `Game.tsx` | Main game canvas – creates a PixiJS `Application`, loads the map, runs the render loop | Pixi `Application`, ticker |
| • `PixiStaticMap.tsx` | Renders the tiled map layers (ground, decorations, collision) | Tile layers, Z‑order |
| • `Player.tsx` | Renders a player sprite, handles animation frames & facing direction | Sprite sheet, animation state |
| • `Character.tsx` | Generic character rendering (NPCs) | Same as `Player` but without input |
| • `Conversation.tsx` | Speech‑bubble UI, typing indicator, message list | UI overlay |
| • `PixiViewport.tsx` | Camera handling – pan/zoom, follow player | Pixi `Viewport` plugin |
| • `MessageInput.tsx`, `Messages.tsx` | Chat UI (backend‑connected) | Not needed for Phase 1 |
| `src/hooks/` | Custom React hooks that provide data & time interpolation | `useHistoricalTime`, `useQuery`, etc. |
| `src/editor/` | Development‑only assets (animation JSON) | Not needed at runtime |
| `src/assets/` (via `public/`) | Tilemap JSON, sprite sheets, fonts | Loaded by Pixi `Loader` |

The frontend is **purely visual** – all game state is pulled from Convex via hooks. For Phase 1 we will **stub the world state** with static Python dictionaries (see `AGENTS.md`).

## 2️⃣ Target Raylib Structure (`ai-town-py/src/renderer/`)

```
./ai-town-py/src/renderer/
├── main_window.py          # Raylib init, main loop, SetTargetFPS(60)
├── game_board.py           # Camera, map rendering, Z‑order handling
├── player_sprite.py        # Sprite sheet loading, animation, facing
├── conversation_hud.py     # Speech bubbles, typing dots, static text
├── input_handler.py        # Keyboard/mouse → movement, camera pan
└── assets.py               # Load textures, tilemap JSON, helper utils
```

All Raylib code **must run on the main thread** and target **60 FPS**.

## 3️⃣ Mapping Table – TS → Raylib

| TS Concept (src) | Raylib Equivalent (renderer) | Implementation Notes |
|------------------|------------------------------|----------------------|
| **React root / `<App />`** | `main_window.py` creates the window and starts the render loop | No virtual DOM – just a `while not WindowShouldClose():` loop |
| **Pixi `Application`** | Raylib window + main loop (`InitWindow`, `BeginDrawing`, `EndDrawing`) | Use `SetTargetFPS(60)` |
| **Pixi `Ticker`** | Raylib’s per‑frame loop (the `while` loop) | Update game state each iteration |
| **Pixi `Viewport` (camera)** | `game_board.py` – `Camera2D` struct, `BeginMode2D(camera)` / `EndMode2D()` | Follow the human player; WASD overrides for manual pan |
| **Tilemap JSON (`gentle.js`)** | Load once in `assets.py` → parse JSON → store layers as lists of tile IDs | Convert with existing `util/convert_map.py` to `gentle.json` (already in repo) |
| **Tile layers (ground → objects → players)** | Render order in `game_board.py`: <br>1️⃣ ground tiles <br>2️⃣ decoration tiles <br>3️⃣ conversation indicators <br>4️⃣ player sprites <br>5️⃣ HUD | Use separate draw calls per layer |
| **Sprite sheet (`LoadTexture`)** | `player_sprite.py` loads each spritesheet via `LoadTexture` | Keep the same PNG assets from `data/spritesheets/` |
| **Animation frames** | Track `frame_index`, `frame_time`, `direction` → compute source rectangle for `DrawTextureRec` | Same logic as `Player.tsx` (frame selection based on movement) |
| **Facing direction** | Flip texture horizontally (`DrawTextureRec` with negative width) or use separate frames | Mirrors `facing` prop in `Player.tsx` |
| **Speech bubble UI** | `conversation_hud.py` draws a rectangle + text above a player using `DrawText` and a small background texture | Static placeholder text for Phase 1 |
| **Typing indicator (dots)** | Simple animated ellipsis drawn in the bubble | Use a timer to cycle dot count |
| **Input handling (WASD, mouse)** | `input_handler.py` reads `IsKeyDown(KEY_W)` etc., updates player position & camera offset | Raylib input functions are synchronous |
| **Global state (world dict)** | `assets.py` or a dedicated `state.py` module holds static dicts for map, characters, NPC positions | No Convex calls yet |
| **Hooks (`useHistoricalTime`, `useQuery`)** | Not needed – replace with direct reads from the static dicts each frame |
| **Toast / debug panels** | Optional – can be added later with `DrawText` overlays |

## 4️⃣ Step‑by‑Step Porting Plan

1. **Generate the Raylib Map Data**  
   - Run the existing conversion script:  
     ```bash
     python src/util/convert_map.py   # produces ai-town-py/data/gentle.json
     ```  
   - Verify the JSON contains layers (`ground`, `decorations`, `objects`, etc.).

2. **Create Asset Loader (`assets.py`)**  
   - Load the map JSON once.  
   - Load all sprite sheet PNGs from `data/spritesheets/`.  
   - Expose helper functions: `get_tile_texture(tile_id)`, `get_character_sprite(name)`.

3. **Implement `main_window.py`**  
   - `InitWindow(screen_width, screen_height, "AI Town")`  
   - `SetTargetFPS(60)`  
   - Instantiate `GameBoard`, `InputHandler`, `ConversationHUD`.  
   - Main loop: process input → update state → `BeginDrawing()` → clear background → render board → render HUD → `EndDrawing()`.

4. **Port the Map Renderer (`game_board.py`)**  
   - Load map layers from the JSON.  
   - For each visible tile, compute screen position using camera offset and draw with `DrawTextureRec`.  
   - Render order follows the table above.  
   - Add a simple **camera** (`Camera2D`) that follows the player’s `x, y` coordinates.

5. **Port Player Sprite (`player_sprite.py`)**  
   - Load the player’s sprite sheet texture.  
   - Store animation frames (source rectangles).  
   - Update `frame_index` based on movement speed and elapsed time.  
   - Draw with `DrawTextureRec`, applying horizontal flip for left/right facing.

6. **Port Conversation HUD (`conversation_hud.py`)**  
   - For each character that has a `conversation` flag, draw a bubble above its head.  
   - Use `DrawRectangleRounded` for the bubble background and `DrawText` for the placeholder text.  
   - Animate typing dots with a simple timer.

7. **Port Input Handler (`input_handler.py`)**  
   - Map WASD to `player.position.x/y` changes.  
   - Map arrow keys (or additional keys) to manual camera pan (override auto‑follow).  
   - Optionally handle mouse clicks for future interactions.

8. **Stub World State**  
   - Create a `state.py` (or inside `assets.py`) containing:  
     - `MAP_DATA` (from `gentle.json`)  
     - `CHARACTERS` list (mirroring `data/characters.ts`)  
     - `PLAYER` dict with position, direction, animation state.  
   - This will be the source of truth for the renderer.

9. **Testing the Render Loop**  
   - Run `python -m ai-town-py.renderer.main_window` (or create an entry script `main.py`).  
   - Verify:  
     - Map tiles appear in correct order.  
     - Player sprite moves with WASD and animates.  
     - Camera follows the player.  
     - A static speech bubble shows above the player.

10. **Iterate & Refine**  
    - Compare visual output with the original PixiJS version (`src/components/Game.tsx`).  
    - Adjust tile size, scaling, and camera smoothing to match.  
    - Add any missing decoration layers.  
    - Once the basic rendering is solid, you can start adding NPC movement and real chat bubbles.

## 5️⃣ Files to Create / Modify (in `ai-town-py/src/renderer/`)

| File | Responsibility |
|------|-----------------|
| `main_window.py` | Window init, main loop, orchestrates other modules |
| `game_board.py` | Map loading, tile drawing, camera handling |
| `player_sprite.py` | Sprite sheet handling, animation, facing |
| `conversation_hud.py` | Speech bubbles, typing dots, static text |
| `input_handler.py` | Keyboard/mouse → player & camera movement |
| `assets.py` | Texture loading, map JSON parsing, helper getters |
| `state.py` (optional) | Static world data (map, characters, player) |

All files should be placed under `./ai-town-py/src/renderer`.

## 6️⃣ Recommended Development Workflow

1. **Read the TS source** – open the key components listed in Section 1 to understand the data flow.  
2. **Create a small prototype** – start with just the map rendering (`game_board.py`) and verify tile placement.  
3. **Add the player sprite** – implement movement and animation; test with WASD.  
4. **Add camera follow** – ensure the player stays centered.  
5. **Add the conversation HUD** – static text for now.  
6. **Commit after each functional milestone** (map, player, camera, HUD).  
7. **Run lint/format** – `ruff` and `black` are already configured for the repo.

## 7️⃣ OpenSpec Checklist (Phase 1)

- [ ] **Map renders correctly** – all layers, correct Z‑order.
- [ ] **Player walks** between two points with proper animation.
- [ ] **Speech bubble** appears above the player (static placeholder).
- [ ] **Camera follows** the active player.
- [ ] **Input handler** moves the player on screen.

Once the above items are verified, Phase 1 is complete and you can move on to backend integration.

## 8️⃣ Quick Reference – Raylib API Calls Used

| Goal | Raylib Function |
|------|-----------------|
| Init window | `InitWindow(width, height, title)` |
| Set FPS | `SetTargetFPS(60)` |
| Begin frame | `BeginDrawing()` |
| Clear screen | `ClearBackground(RAYWHITE)` |
| Draw texture region | `DrawTextureRec(texture, sourceRect, position, WHITE)` |
| Camera 2D | `Camera2D { target, offset, rotation, zoom }` + `BeginMode2D(camera)` / `EndMode2D()` |
| Keyboard input | `IsKeyDown(KEY_W)`, `IsKeyDown(KEY_A)`, … |
| Load texture | `LoadTexture(path)` |
| Draw text | `DrawText(text, x, y, fontSize, color)` |
| Draw rounded rectangle | `DrawRectangleRounded(rect, roundness, segments, color)` |
| End frame | `EndDrawing()` |
| Close window | `CloseWindow()` |

---

*This document is intended to be saved as `port.md` in the repository root.*