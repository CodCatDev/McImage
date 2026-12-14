# McImage (c) CodCatDev 2026
# https://github.com/CodCatDev/McImage

from dataclasses import dataclass
from pathlib import Path
from os import path
from PIL import Image
from collections.abc import Callable
from .convertHard import lampsHard

@dataclass(frozen=True)
class _ConvertType:
    pillowMode: str
    options: dict
    hard: Callable[[Image.Image], Image.Image] | None = None

@dataclass
class ConvertingTypes:
    Lamps: _ConvertType = _ConvertType(
        pillowMode="1",
        options={"dither": Image.Dither.NONE},
        hard=lampsHard
    )

@dataclass
class DecodedImage:
    originalImage: Image.Image
    convertedImage: Image.Image
    size: int
    isResized: bool
    convertType: _ConvertType

class ImageDecoder:
    def __init__(self, filePath: str, resize: bool = False, size: int = 32) -> None:
        self.imagePath: str = filePath
        self.resize: bool = resize
        self.size: int = size
        self.error: str | None = None

        self.absImagePath: str = path.join(Path.cwd(), self.imagePath)
        if not path.isfile(self.absImagePath):
            self.error = f"Error: File '{filePath}' doesnt exists!"
            return

        self.img: Image.Image = Image.open(self.absImagePath)
        self.convImg: Image.Image = self.img.copy()
        if self.resize:
            self.convImg = self.convImg.resize(size=(self.size, self.size), resample=Image.Resampling.LANCZOS)
    
    def getError(self) -> tuple[bool, str | None]:
        isError: bool = False
        if type(self.error) == "str": isError = True
        return (isError, self.error)

    def convertTo(self, convertType: _ConvertType) -> DecodedImage:
        self.convertType: _ConvertType = convertType
        if type(convertType.hard) != None: self.convImg = convertType.hard(self.convImg)   # pyright: ignore[reportOptionalCall]
        self.convImg = self.convImg.convert(mode=convertType.pillowMode, **convertType.options)
        return DecodedImage(
            self.img,
            self.convImg,
            self.size,
            self.resize,
            self.convertType
        )
    
    def saveConvertedImage(self, path: str) -> bool:
        savePath: Path = Path(path)
        savePath.parent.mkdir(parents=True, exist_ok=True)
        try:
            self.convImg.save(savePath.with_stem(f"{savePath.stem}-bw"))
            return True
        except:
            return False