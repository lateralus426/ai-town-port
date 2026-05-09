import pytest
from pathlib import Path
from unittest.mock import patch, MagicMock

# Mock the real raylib functions
with patch('raylib.LoadTexture') as mock_load:
    mock_load.return_value = MagicMock()

from ai_town_py.renderer import assets

DATA_DIR = Path(__file__).parents[2] / "ai_town_py" / "data"


class TestAssets:
    def test_load_map(self):
        # Test loading the map JSON
        map_data = assets.load_map(DATA_DIR / "gentle.json")
        assert isinstance(map_data, dict)
        assert "ground" in map_data

    def test_load_sprite_sheets(self):
        # Test sprite sheet loading
        textures = assets.load_sprite_sheets(DATA_DIR / "spritesheets")
        assert isinstance(textures, dict)
        assert "player" in textures

    def test_get_tile_texture(self):
        # Test tile texture loading
        tex = assets.get_tile_texture(5)
        assert isinstance(tex, MagicMock)

    def test_get_character_sprite(self):
        # Test character sprite loading
        sprite = assets.get_character_sprite("player")
        assert isinstance(sprite, MagicMock)