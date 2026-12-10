import struct

CELLS = 128


def word(value):
    if type(value) is not int or not 0 <= value <= 65535:
        raise ValueError('sample outside unsigned 16-bit range')
    return value


def pack(values):
    return struct.pack('<%dH' % len(values), *values)


def unpack(data):
    if len(data) % 2:
        raise ValueError('partial sample')
    return struct.unpack('<%dH' % (len(data) // 2), data)
