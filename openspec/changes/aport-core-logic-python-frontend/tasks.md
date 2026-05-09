# Implementation Tasks

These tasks implement the `frontend-raylib-renderer` capability from the proposal.

## Prerequisites
- Raylib 5.x Python bindings installed
- Map data converted from `ai-town/data/gentle.js` to `ai-town-py/data/gentle.json`
- Sprite sheets copied from `ai-town/data/spritesheets/` to `ai-town-py/data/spritesheets/`

## Tasks

### 1. Create `assets.py` – Load textures and map data
- [x] Load map JSON from `ai-town-py/data/gentle.json`
- [x] Load all sprite sheet textures via `LoadTexture()`
- [x] Expose helper functions: `get_tile_texture(tile_id)`, `get_character_sprite(name)`

### 2. Create `input_handler.py` – Handle keyboard input
- [x] Map WASD to player movement
- [x] Map arrow keys to camera pan override
- [x] Return input state struct for use by game loop

### 3. Create `player_sprite.py` – Sprite sheet and animation
- [x] Load player sprite sheet texture
- [x] Track animation state: `frame_index`, `frame_time`, `direction`
- [x] Provide draw function with facing flip support

### 4. Create `conversation_hud.py` – Speech bubble UI
- [ ] Draw speech bubble rectangle above a player
- [ ] Render static placeholder text
- [ ] Animate typing dots (optional)

### 5. Create `game_board.py` – Map and camera
- [ ] Load map layers from JSON
- [ ] Implement `Camera2D` for player follow
- [ ] Render tiles in correct Z-order: ground → decorations → players

### 6. Create `main_window.py` – Entry point
- [ ] Initialize Raylib window with `InitWindow()`
- [ ] Set target FPS to 60 with `SetTargetFPS(60)`
- [ ] Main render loop: process input → update state → render
- [ ] Integrate all modules: assets, input, player, HUD, game_board

### 7. Stub world state
- [ ] Create static dictionaries for map, characters, player position
- [ ] Replace TS hooks with direct reads from stub

### 8. Test and verify
- [ ] Map renders with correct tile layers
- [ ] Player animates while moving
- [ ] Camera follows player
- [ ] Speech bubble appears above player