import struct

from .head_meter import measure
from .latch import Latch


class Head:
    def __init__(self):
        self.bank = Latch()

    def expose(self, scan):
        cells = scan.snapshot()
        self.bank.load(struct.pack('<HHII', *measure(cells)))
        return cells
