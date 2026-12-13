# McImage (c) CodCatDev 2026
# https://github.com/CodCatDev/McImage

from dataclasses import dataclass
from pathlib import Path
from os import path, fspath
from PIL import Image
from enum import Enum

class ConvertTypes(Enum):
#   Name     = (IsHasOptions, PILLOW Mode)
    Lamps    = (False, "1")

@dataclass
class DecodedImage:
    originalImage: Image.Image
    convertedImage: Image.Image
    size: int
    isResized: bool
    convertType: ConvertTypes

class ImageDecoder:
    def __init__(self, filePath: str, resize: bool = False, size: int = 32) -> None:
        self.imagePath: str = filePath
        self.resize: bool = resize
        self.size: int = size

        self.absImagePath: str = path.join(Path.cwd(), self.imagePath)
        if not path.isfile(self.absImagePath):
            raise FileNotFoundError(f"File not found: {self.absImagePath}")

        self.img: Image.Image = Image.open(self.absImagePath)
        self.convImg: Image.Image = Image.open(self.absImagePath)
        if self.resize:
            self.convImg = self.convImg.resize(size=(self.size, self.size), resample=Image.Resampling.LANCZOS)

    def convertTo(self, convertType: ConvertTypes) -> DecodedImage:
        self.convertType: ConvertTypes = convertType
        if not convertType.value[0]:
            self.convImg.convert(mode=convertType.value[1])
        return DecodedImage(
            self.img,
            self.convImg,
            self.size,
            self.resize,
            self.convertType
        )