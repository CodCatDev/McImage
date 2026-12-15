# McImage (c) CodCatDev 2026
# https://github.com/CodCatDev/McImage

from mcrcon import MCRcon


class RCON:
    def __init__(self, ip: str, password: str, port: int = 25575, tlsmode: int = 0, timeout: int = 5) -> None:
        self.ip: str = ip
        self.password: str = password
        self.port: int = port
        self.tlsmode: int = tlsmode
        self.timeout: int = timeout
        self.connected: bool = False
        self.mcr: MCRcon = MCRcon(ip, password, port, tlsmode, timeout)

    def connect(self) -> bool:
        if not self.connected:
            try:
                self.mcr.connect()
                self.connected = True
                return True
            except Exception as e:
                print(f"Error: Fail connecting to {self.ip}:{self.port} - {e}")
                return False
        else:
            print("Warning: Already connected.")
            return True
    
    def disconnect(self) -> bool:
        if self.connected:
            try:
                self.mcr.disconnect()
                return True
            except Exception as e:
                print(f"Error: Fail disconnecting to {self.ip}:{self.port} - {e}")
                return False
        else:
            print('Warning: Not currently in a connection.')
            return True