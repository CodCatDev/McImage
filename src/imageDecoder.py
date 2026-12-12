from PIL import Image

class ImageDecoder:
    @classmethod
    def decodeImage(cls, path: str, size: int = 16) -> list[list[int]]:
        img: Image.Image  = Image.open(fp=path).resize(size=(size, size), resample=Image.Resampling.LANCZOS).convert(mode='1')  # pyright: ignore[reportUnknownMemberType]

        saveImg: str = ".".join(path.split(".")[:-1]) + "-bw.png"
        img.save(saveImg)

        # generating grid бебе, а можно за меня все сделают челики :(
        grid: list[list[int]] = []
        for y in range(size):
            row: list[int] = []
            for x in range(size):
                pixel: float = float(img.getpixel((x, y)))  # pyright: ignore[reportArgumentType]
                if pixel == 0.0: row.append(0)
                else: row.append(1)
            grid.append(row)
        
        return grid
