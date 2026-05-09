"""Utility module for loading map data and textures used by the Raylib renderer.

This module provides:
- `load_map(path)`: Load the converted Tiled JSON map.
- `load_sprite_sheets(dir_path)`: Load all PNG sprite sheets in a directory.
- Helper functions `get_tile_texture(tile_id)` and `get_character_sprite(name)`
  that return Raylib texture objects.
"""

import json
import os
from pathlib import Path
from typing import Dict, Any

from raylib import LoadTexture

# Base directories (relative to repository root)
PROJECT_ROOT = Path(__file__).parents[2]
DATA_DIR = PROJECT_ROOT / "ai_town_py" / "data"
MAP_PATH = DATA_DIR / "gentle.json"
SPRITE_DIR = DATA_DIR / "spritesheets"

# Cache dictionaries
_tile_textures: Dict[int, Any] = {}
_character_textures: Dict[str, Any] = {}


def load_map(path: Path = MAP_PATH) -> Dict[str, Any]:
    """Load the JSON map exported from Tiled.

    Returns a dictionary with layer information (ground, decorations, objects, …).
    """
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def load_sprite_sheets(dir_path: Path = SPRITE_DIR) -> Dict[str, Any]:
    """Load every PNG file in ``dir_path`` as a Raylib texture.

    The resulting dict maps the filename (without extension) to the loaded texture instance.
    """
    textures: Dict[str, Any] = {}
    for file in os.listdir(dir_path):
        if file.lower().endswith(".png"):
            name = Path(file).stem
            tex_path = dir_path / file
            textures[name] = LoadTexture(str(tex_path))
    return textures


def get_tile_texture(tile_id: int) -> Any:
    """Return a texture for a given tile ID.

    The original project stores tile graphics in a tileset PNG. For simplicity we
    assume each tile ID maps to a separate PNG located at
    ``data/tiles/<tile_id>.png``. If the texture has already been loaded it is
    returned from cache.
    """
    if tile_id in _tile_textures:
        return _tile_textures[tile_id]
    # Fallback: try to load from a conventional tiles directory
    tile_path = DATA_DIR / "tiles" / f"{tile_id}.png"
    texture = LoadTexture(str(tile_path))
    _tile_textures[tile_id] = texture
    return texture


def get_character_sprite(name: str) -> Any:
    """Return a sprite sheet texture for a character name.

    ``name`` should correspond to a key in the ``spritesheets`` directory.
    """
    if name in _character_textures:
        return _character_textures[name]
    texture = LoadTexture(str(SPRITE_DIR / f"{name}.png"))
    _character_textures[name] = texture
    return texture
