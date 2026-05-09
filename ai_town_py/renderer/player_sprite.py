"""Simple player sprite handling for Raylib.

This implementation provides a minimal animation system that mimics the
Behaviour of the original PixiJS `Player` component. It loads a sprite sheet,
tracks the current frame, and draws the sprite with optional horizontal flip.
"""

from dataclasses import dataclass
from typing import Any
from pathlib import Path
import time

from raylib import LoadTexture, Color, Rectangle, DrawTextureRec
from ai_town_py.renderer.vector2 import Vector2

SPRITE_PATH = Path(__file__).parents[3] / "ai_town_py" / "data" / "spritesheets" / "player.png"

@dataclass
class SpriteState:
    texture: Any
    frame_w: int = 32
    frame_h: int = 32
    frame_index: int = 0
    frame_time: float = 0.0
    direction: str = "+"
    speed: float = 4.0  # frames per second

    def update(self, dt: float) -> None:
        """Advance animation frame based on elapsed time."""
        self.frame_time += dt
        if self.frame_time >= 1.0 / self.speed:
            self.frame_time = 0.0
            self.frame_index = (self.frame_index + 1) % 4

    def draw(self, position: Vector2) -> None:
        """Draw the current frame with optional horizontal flip."""
        source = Rectangle(
            self.frame_w * self.frame_index,
            0,
            self.frame_w,
            self.frame_h
        )
        target = Rectangle(position.x, position.y, self.frame_w, self.frame_h)
        # Raylib's DrawTextureRec handles the rendering
        DrawTextureRec(self.texture, source, target, Color.WHITE)

if __name__ == "__main__":
    from raylib import InitWindow, SetTargetFPS, BeginDrawing, ClearBackground, EndDrawing, Vector2, WindowShouldClose

    InitWindow(640, 480, "Player Sprite Demo")
    SetTargetFPS(60)
    sprite = SpriteState(LoadTexture(str(SPRITE_PATH)))
    player_pos = Vector2(300, 200)
    last_t = time.time()

    while not WindowShouldClose():
        t = time.time()
        dt = t - last_t
        last_t = t
        sprite.update(dt)
        
        BeginDrawing()
        ClearBackground(Color.RAYWHITE)
        sprite.draw(player_pos)
        EndDrawing()