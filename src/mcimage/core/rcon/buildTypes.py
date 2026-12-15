# McImage (c) CodCatDev 2026
# https://github.com/CodCatDev/McImage

from dataclasses import dataclass
from typing import Any, Callable, cast
from PIL import Image
from mcimage.core.rcon import build
from .connect import RCON


def buildLamps(img: Image.Image, conn: RCON, coords: tuple[int, int, int], resized: bool, size: int, **args) -> tuple[bool, str, int, int]:
    blocks: dict[int | str, str | None] = {
        "fill": "minecraft:redstone_lamp",
        1: "minecraft:redstone_block",
        0: None
    }
    if args.get("invert") is True:
        blocks[1], blocks[0] = blocks[0], blocks[1]

    if not conn.connected and not conn.connect():
        return False, f"Connecting error", 0, 0
    
    sx, sy, sz = coords
    xEnd: int = sx + (size - 1)
    zEnd: int = sz + (size - 1)
    conn.mcr.command(f"fill {sx} {sy} {sz} {xEnd} {sy-1} {zEnd} air")
    conn.mcr.command(f"fill {sx} {sy} {sz} {xEnd} {sy} {zEnd} {blocks["fill"]}")

    pixels = img.load()  # pyright: ignore[reportAssignmentType]
    
    blockCount: int = 0
    blockAll: int = size * size
    x: int = 0
    for pixelX in range(size):
        z = 0
        for pixelY in range(size):
            pixel: int = 1 if pixels[pixelX, pixelY] else 0  # pyright: ignore[reportOptionalSubscript]
            if pixel != 0: 
                conn.mcr.command(f"setblock {x} {sy-1} {z} {blocks[pixel]}")
                blockCount += 1
            print(pixel, x, z)
            z += 1
        x += 1
    return True, "", blockAll, blockCount

@dataclass
class MethodIDs:
    lampsMode: Callable[[Image.Image, RCON, tuple[int, int, int], bool, int], tuple[bool, str, int, int]] = buildLamps