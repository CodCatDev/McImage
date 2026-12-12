from imageDecoder import ImageDecoder
from connect import RCON
import time

grid: list[list[int]] = ImageDecoder.decodeImage("test.image2.png")
print(grid)

rcon: RCON = RCON("password123")
rcon.connect()
time.sleep(2)
rcon.build(grid)