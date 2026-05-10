---
name: raylib-python
description: >
  Raylib Python CFFI bindings conventions: import style, game loop pattern,
  struct types, texture lifecycle, delta time usage.
---

# raylib-python conventions

import pyray as rl

## Game loop
rl.init_window(800, 600, "Title")
rl.set_target_fps(60)
while not rl.window_should_close():
    dt = rl.get_frame_time()
    # update(dt)
    rl.begin_drawing()
    rl.clear_background(rl.BLACK)
    # draw()
    rl.end_drawing()
rl.close_window()

## Types — always use structs, never plain tuples
pos = rl.Vector2(x, y)
rect = rl.Rectangle(x, y, w, h)
color = rl.Color(r, g, b, a)

## Texture lifecycle (order matters — crashes if wrong)
# AFTER init_window:
tex = rl.load_texture("asset.png")
# BEFORE close_window:
rl.unload_texture(tex)

## Testing headless (no display)
from unittest.mock import patch, MagicMock
with patch("pyray.init_window"), patch("pyray.begin_drawing"):
    ...