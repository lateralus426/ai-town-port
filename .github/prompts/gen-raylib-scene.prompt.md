---
mode: agent
description: Generate a raylib scene/screen from a React/TSX component
tools: [search/codebase, read_file, write_file]
---

Convert the React screen `${input:componentFile:Path to the .tsx component}` to a Python raylib scene.

## Rules
- `useState` → instance variables on a Scene class
- `useEffect` → `scene.on_enter()` / `scene.on_exit()` methods
- JSX render → `scene.draw(dt: float)` method called inside `begin_drawing()`
- Event handlers (`onClick`) → checked via `rl.is_mouse_button_pressed()` in `scene.update(dt)`
- Output to `src/scenes/${input:sceneName:Output scene name}.py`