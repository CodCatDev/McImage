# McImage (c) CodCatDev 2026
# https://github.com/CodCatDev/McImage

from pathlib import Path
from os import path
from typing import Callable
from PIL import Image
from .connect import RCON
from .buildTypes import MethodIDs


class Builder:
    def __init__(self, connection: RCON) -> None:
        self.conn: RCON = connection
        self.error: str | None = None
        self.debug: dict[str, str | int] = {}
    
    def build(self, imgPath: str, startCoords: tuple[int, int, int], resized: bool, size: int, methodID: str) -> tuple[bool, str, int, int]:
        func: Callable[[Image.Image, RCON, tuple[int, int, int], bool, int], tuple[bool, str, int, int]] = getattr(MethodIDs(), methodID)
        if not func is None:
            absImagePath: Path = Path.cwd() / imgPath
            if not path.isfile(absImagePath):
                print("Error: File doesn't exist!")
                return False, "", 0, 0
            img: Image.Image = Image.open(absImagePath)
            if not self.conn.connected: self.conn.connect()
            return func(
                img,
                self.conn,
                startCoords,
                resized,
                size
            )
        else:
            return False, "", 0, 0
    
    def getError(self) -> tuple[bool, str | None]:
        isError: bool = False
        if type(self.error) == "str": isError = True
        return (isError, self.error)