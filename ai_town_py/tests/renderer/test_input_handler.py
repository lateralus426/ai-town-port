import pytest
from unittest.mock import patch, MagicMock

# Mock Raylib's IsKeyDown function for all keys
with patch('raylib.IsKeyDown') as mock_is_key_down:
    mock_is_key_down.return_value = True
    from ai_town_py.renderer.input_handler import InputHandler, InputState
    from ai_town_py.renderer.vector2 import Vector2

def test_input_state_initial():
    """Ensure InputState starts with zeroed movement/pan values."""
    state = InputState()
    assert state.move_x == 0.0
    assert state.move_y == 0.0
    assert state.pan_x == 0.0
    assert state.pan_y == 0.0

def test_process_returns_state():
    """process() should return an InputState instance."""
    handler = InputHandler()
    state = handler.process(0.016)
    assert isinstance(state, InputState)

def test_dt_scaling_and_movement():
    """Movement values should be scaled by dt and non-zero when keys are pressed."""
    handler = InputHandler()
    state = handler.process(0.016)
    # Since all keys are mocked as pressed, movement should be non-zero
    assert state.move_x != 0.0
    assert state.move_y != 0.0
    assert state.pan_x != 0.0
    assert state.pan_y != 0.0

def test_get_position_delta_and_pan_delta():
    """Convenience getters should return Vector2 objects."""
    handler = InputHandler()
    pos_delta = handler.get_position_delta()
    pan_delta = handler.get_pan_delta()
    assert isinstance(pos_delta, Vector2)
    assert isinstance(pan_delta, Vector2)