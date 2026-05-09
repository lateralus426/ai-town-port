import pytest
from unittest.mock import MagicMock, patch

mock_texture = MagicMock()
with patch('raylib.LoadTexture', return_value=mock_texture):
    from ai_town_py.renderer.player_sprite import SpriteState
    from ai_town_py.renderer.vector2 import Vector2


class TestPlayerSprite:
    def test_sprite_state_init(self):
        sprite = SpriteState(mock_texture)
        assert sprite.texture == mock_texture
        assert sprite.frame_w == 32
        assert sprite.frame_h == 32
        assert sprite.frame_index == 0
        assert sprite.frame_time == 0.0
        assert sprite.direction == "+"
        assert sprite.speed == 4.0

    def test_update_frame_index(self):
        sprite = SpriteState(mock_texture, speed=4.0)
        initial_index = sprite.frame_index
        sprite.update(0.25)  # 1/4 second = 1 frame at 4 FPS
        assert sprite.frame_index != initial_index

    def test_update_frame_wrap(self):
        sprite = SpriteState(mock_texture, speed=4.0)
        sprite.frame_index = 3  # Last frame
        sprite.update(0.25)
        assert sprite.frame_index == 0

    def test_direction_change(self):
        sprite = SpriteState(mock_texture)
        sprite.direction = "-"
        assert sprite.direction == "-"

    def test_draw_method_exists(self):
        sprite = SpriteState(mock_texture)
        assert hasattr(sprite, 'draw')
        assert callable(sprite.draw)

    def test_draw_with_position(self):
        with patch('raylib.DrawTextureRec') as mock_draw:
            sprite = SpriteState(mock_texture)
            pos = Vector2(100, 100)
            sprite.draw(pos)
            assert mock_draw.called