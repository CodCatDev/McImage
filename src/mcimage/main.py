# McImage (c) CodCatDev 2026
# https://github.com/CodCatDev/McImage

from .core.image.decoder import DecodedImage
from .core.image.decoder import ImageDecoder, ConvertingTypes
from .core.rcon.connect import RCON
from .core.rcon.build import Builder


def main() -> int:
    img: ImageDecoder = ImageDecoder("tests/testL.image1.png", resize=True, size=32)
    print(img.absImagePath)
    convImg: DecodedImage = img.convertTo(ConvertingTypes.Lamps)
    img.saveConvertedImage("tests/testC.image1.png")

    conn: RCON = RCON("127.0.0.1", "password123")
    print(conn.connect())

    build: Builder = Builder(conn)
    print(build.build(
        "tests/testC.image1-bw.png",
        (0, 10, 0),
        True,
        32,
        convImg.methodID
    ))
    print(build.getError())

    return 0

if __name__ == "__main__":
    main()