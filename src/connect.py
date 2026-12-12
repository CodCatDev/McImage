from mcrcon import MCRcon

class RCON:
    def __init__(self, password: str, ip: str = "127.0.0.1", port: int = 25575, timeout: int = 10) -> None:
        self.ip: str = ip
        self.port: int = port
        self.password: str = password
        self.timeout: int = timeout
        self.mcr: MCRcon = MCRcon(self.ip, self.password, port=self.port, timeout=self.timeout)

        print("rcon init done")
    
    def connect(self) -> bool:
        try:
            self.mcr.connect()
            print("rcon connect done")
            return True
        except Exception as e:
            print(f"rcon connect failed: {e}")
            return False
    
    def build(self, grid: list[list[int]], startPos: tuple[float, float, float] = (0.0, 90.0, 0.0), size: int = 16) -> bool:
        # сначала ставим лампы
        print("start building")
        x,y,z = int(startPos[0]), int(startPos[1]), int(startPos[2])
        self.mcr.command(f"fill {x} {y+1} {z} {x+(size-1)} {y+1} {z+(size-1)} minecraft:redstone_lamp")

        # погнали заполнять редстоун
        rowI: int = 0
        for row in grid:
            blockI: int = 0
            for block in row:
                if block == 1: self.mcr.command(f"setblock {x+blockI} {y} {z+rowI} minecraft:redstone_block")
                blockI += 1
            rowI += 1
        print("done building")
        return True
