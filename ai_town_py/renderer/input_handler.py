"""Keyboard handling module for the Raylib frontend.

Maps WASD/arrow keys to movement inputs and camera pan overrides.
"""

from dataclasses import dataclass
from raylib import IsKeyDown, KEY_W, KEY_S, KEY_A, KEY_D, KEY_UP, KEY_DOWN, KEY_LEFT, KEY_RIGHT
from ai_town_py.renderer.vector2 import Vector2

@dataclass
class InputState:
    """Encapsulates the current input state for the game loop."""
    move_x: float = 0.0
    move_y: float = 0.0
    pan_x: float = 0.0
    pan_y: float = 0.0

class InputHandler:
    """Process keyboard state each frame and return a structured input object.
    
    WASD controls player movement.
    Arrow keys override camera pan (for debugging/dev).
    """
    
    def __init__(self):
        self.state = InputState()
    
    def process(self, dt: float) -> InputState:
        """Update the input state based on currently pressed keys.
        
        Args:
            dt: Delta time (seconds) since last frame
            
        Returns:
            InputState with updated movement values normalized by dt
        """
        self.state.move_x = 0.0
        self.state.move_y = 0.0
        self.state.pan_x = 0.0
        self.state.pan_y = 0.0
        
        # WASD movement
        if IsKeyDown(KEY_W):
            self.state.move_y = -1.0
        if IsKeyDown(KEY_S):
            self.state.move_y = 1.0
        if IsKeyDown(KEY_A):
            self.state.move_x = -1.0
        if IsKeyDown(KEY_D):
            self.state.move_x = 1.0
            
        # Arrow keys for camera panning (debug override)
        if IsKeyDown(KEY_UP):
            self.state.pan_y = -1.0
        if IsKeyDown(KEY_DOWN):
            self.state.pan_y = 1.0
        if IsKeyDown(KEY_LEFT):
            self.state.pan_x = -1.0
        if IsKeyDown(KEY_RIGHT):
            self.state.pan_x = 1.0
            
        # Apply dt for frame-rate independent speed
        self.state.move_x *= 200.0 * dt
        self.state.move_y *= 200.0 * dt
        self.state.pan_x *= 150.0 * dt
        self.state.pan_y *= 150.0 * dt
        
        return self.state
    
    def get_position_delta(self) -> Vector2:
        """Convenience method for getting movement delta as a Vector2."""
        return Vector2(self.state.move_x, self.state.move_y)
    
    def get_pan_delta(self) -> Vector2:
        """Convenience method for getting pan delta as a Vector2."""
        return Vector2(self.state.pan_x, self.state.pan_y)