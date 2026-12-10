import struct

BANK = struct.Struct('<6H')


class Latch:
    def __init__(self):
        self._image = bytes(BANK.size)

    def load(self, image):
        words = BANK.unpack(image)
        self._image = BANK.pack(*words)

    def read(self):
        return self._image
