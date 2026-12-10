import struct

from .samples import CELLS
from .latch import BANK

PREFIX = struct.Struct('<2sB12s')
MAX_WIRE = PREFIX.size + 2 * CELLS + 1 + 4


def encode(count, bank):
    if len(bank) != BANK.size:
        raise ValueError('invalid latch width')
    return PREFIX.pack(b'TL', count, bank)


def decode(body):
    if len(body) < PREFIX.size + 1:
        raise ValueError('short line')
    magic, count, bank = PREFIX.unpack_from(body)
    if magic != b'TL' or count not in (CELLS - 1, CELLS):
        raise ValueError('invalid line header')
    if len(body) != PREFIX.size + 2 * count + 1:
        raise ValueError('sample area has wrong length')
    return count, bank
