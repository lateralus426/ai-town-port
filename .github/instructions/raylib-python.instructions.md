---
applyTo: "**/*.py"
---

# raylib-python coding standards

- Import raylib as: `import pyray as rl` or use the C-style `raylib` module
- Game loop pattern:
  ```python
  rl.init_window(800, 600, "Game")
  while not rl.window_should_close():
      rl.begin_drawing()
      rl.clear_background(rl.BLACK)
      # draw here
      rl.end_drawing()
  rl.close_window()
  ```
- Use `rl.Vector2`, `rl.Rectangle`, `rl.Color` structs — never plain tuples
- Textures must be loaded AFTER `init_window`, unloaded BEFORE `close_window`
- Use `rl.get_frame_time()` for delta time, never `time.sleep()`