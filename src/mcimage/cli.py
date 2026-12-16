# McImage (c) CodCatDev 2026
# https://github.com/CodCatDev/McImage

import argparse
from pathlib import Path

from .core.image.decoder import DecodedImage, ImageDecoder, ConvertingTypes
from .core.rcon.connect import RCON
from .core.rcon.build import Builder


def parseArgs() -> argparse.Namespace:
    parser: argparse.ArgumentParser = argparse.ArgumentParser(
        prog="mcimage",
        description="CLI Beta for McImage",
    )
    parser.add_argument(
        "image",
        type=Path,
        help="Image path",
    )
    parser.add_argument(
        "ip",
        type=str,
        help="IP-adress of RCON Server",
    )
    parser.add_argument(
        "password",
        type=str,
        help="RCON Password",
    )
    parser.add_argument(
        "-s", "--size",
        type=int,
        default=32,
        help="Image size in pixels (1 pixel = 1 block) (resizing automaticly)",
    )
    parser.add_argument(
        "-c", "--coords",
        type=int,
        nargs=3,
        default=[0, 10, 0],
        metavar=("X", "Y", "Z"),
        help="Start coordinates",
    )
    parser.add_argument(
        "-o", "--output",
        type=Path,
        default=None,
        help="Path to save converted image (default: current opened dir)",
    )
    return parser.parse_args()


def cli() -> int:
    args: argparse.Namespace = parseArgs()

    if not args.image.is_file():
        print(f"ERROR: File not found - {args.image}")
        return 1

    outputPath: Path = args.output or args.image

    img: ImageDecoder = ImageDecoder(str(args.image), resize=True, size=args.size)
    print(img.absImagePath)

    conv_img: DecodedImage = img.convertTo(ConvertingTypes.Lamps)
    img.saveConvertedImage(str(outputPath))

    conn: RCON = RCON(args.ip, args.password)
    if not conn.connect():
        print("Error: Failed connect to RCON")
        img.cleanCache()
        return 1

    build: Builder = Builder(conn)
    coords: tuple[int, int, int] = (args.coords[0], args.coords[1], args.coords[2])

    result: tuple[bool, str, int, int] = build.build(
        str(outputPath),
        coords,
        True,
        args.size,
        conv_img.methodID,
    )
    print(result)

    error: tuple[bool, str | None] = build.getError()
    if error[0]:
        print(f"BuildingError: {error}")
        img.cleanCache()
        return 1

    img.cleanCache()
    return 0
