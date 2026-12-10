from .header import MAX_WIRE


class Inlet:
    def __init__(self):
        self.buffer = bytearray()
        self.overflow = False

    def feed(self, part):
        if self.overflow:
            return
        if len(part) > MAX_WIRE - len(self.buffer):
            self.overflow = True
            self.buffer.clear()
            return
        self.buffer.extend(part)

    def close(self):
        try:
            if self.overflow:
                raise ValueError('oversized line')
            return bytes(self.buffer)
        finally:
            self.buffer.clear()
            self.overflow = False
