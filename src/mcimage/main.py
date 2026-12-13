# McImage (c) CodCatDev 2026
# https://github.com/CodCatDev/McImage

from .core.imageDecoder import ImageDecoder

def main() -> int:
    img: ImageDecoder = ImageDecoder("tests/testL.image1.png")
    print(img.absImagePath)
    return 0

if __name__ == "__main__":
    main()