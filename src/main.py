from imageDecoder import ImageDecoder
from connect import RCON
import time

grid: list[list[int]] = ImageDecoder.decodeImage("testS.image1.png", invert=True)
print(grid)

rcon: RCON = RCON("password123")
rcon.connect()
time.sleep(2)
rcon.build(grid)