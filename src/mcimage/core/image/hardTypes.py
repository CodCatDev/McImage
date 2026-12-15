# McImage (c) CodCatDev 2026
# https://github.com/CodCatDev/McImage

from PIL import Image


def lampsHard(img: Image.Image) -> Image.Image:
    gray: Image.Image = img.convert("L")
    hist: list[int]  = gray.histogram()
    totalPixels: int = sum(hist)

    if totalPixels == 0:
        return gray.convert("1")

    sumTotal: int  = sum(i * hist[i] for i in range(256))
    sumBg = 0
    weightBg = 0
    maxVariance: float = 0.0  # pyright: ignore[reportRedeclaration]
    threshold = 128

    for i in range(256):
        weightBg += hist[i]
        if weightBg == 0:
            continue

        weightFg: int = totalPixels - weightBg
        if weightFg == 0:
            break

        sumBg += i * hist[i]
        meanBg: float = sumBg / weightBg
        meanFg: float = (sumTotal - sumBg) / weightFg

        variance: float = weightBg * weightFg * (meanBg - meanFg) ** 2
        if variance > maxVariance:
            maxVariance: float = variance
            threshold: int = i

    return gray.point(lambda x: 255 if x > threshold else 0, mode="1")  # pyright: ignore[reportOperatorIssue]