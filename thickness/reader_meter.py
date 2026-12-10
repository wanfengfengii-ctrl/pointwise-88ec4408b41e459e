import struct
import zlib
from functools import reduce
from operator import xor

from .samples import pack


class Record:
    def __init__(self, image):
        self.total, self.parity, self.moment, self.check = struct.unpack('<HHII', image)

    def accepts(self, cells):
        if sum(cells) & 65535 != self.total:
            return False
        if reduce(xor, cells, 0) != self.parity:
            return False
        if sum(i * v for i, v in enumerate(cells)) != self.moment:
            return False
        return zlib.crc32(pack(cells)) == self.check
