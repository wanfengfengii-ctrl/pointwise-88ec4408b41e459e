import zlib

from .samples import pack


def measure(cells):
    total = 0
    parity = 0
    moment = 0
    for position, value in enumerate(cells):
        total += value
        parity ^= value
        moment += position * value
    return total & 65535, parity, moment, zlib.crc32(pack(cells))
