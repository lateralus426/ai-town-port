"""Simple Color and Rectangle classes for Raylib operations."""
from dataclasses import dataclass
from typing import Tuple

# Predefined colors
WHITE = (255, 255, 255, 255)
BLACK = (0, 0, 0, 255)
RED = (255, 0, 0, 255)
GREEN = (0, 255, 0, 255)
BLUE = (0, 0, 255, 255)
YELLOW = (255, 255, 0, 255)

# From raylib module
GRAY = (128, 128, 128, 255)
DARKGRAY = (64, 64, 64, 255)
LIGHTGRAY = (192, 192, 192, 255)
BROWN = (165, 42, 42, 255)
GOLD = (255, 215, 0, 255)
ORANGE = (255, 165, 0, 255)
PURPLE = (128, 0, 128, 255)
VIOLET = (138, 43, 226, 255)
BEIGE = (245, 245, 220, 255)
SKYBLUE = (135, 206, 235, 255)
DARKBLUE = (0, 0, 139, 255)
LIME = (0, 255, 0, 255)
PINK = (255, 192, 203, 255)
MAGENTA = (255, 0, 255, 255)

@dataclass
class Color:
    r: int = 255
    g: int = 255
    b: int = 255
    a: int = 255
    
    def to_tuple(self) -> Tuple[int, int, int, int]:
        return (self.r, self.g, self.b, self.a)

@dataclass
class Rectangle:
    x: float = 0.0
    y: float = 0.0
    width: float = 0.0
    height: float = 0.0
    
    def to_tuple(self) -> Tuple[float, float, float, float]:
        return (self.x, self.y, self.width, self.height)