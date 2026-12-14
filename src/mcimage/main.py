# McImage (c) CodCatDev 2026
# https://github.com/CodCatDev/McImage

from .core.image.decoder import ImageDecoder, ConvertingTypes

def main() -> int:
    img: ImageDecoder = ImageDecoder("tests/test.swetliy.png", resize=True, size=32)
    print(img.absImagePath)
    img.convertTo(ConvertingTypes.Lamps)
    img.saveConvertedImage("tests/testC.swetliy.png")
    return 0

if __name__ == "__main__":
    main()