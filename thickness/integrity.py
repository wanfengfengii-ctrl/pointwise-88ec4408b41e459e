import struct
import zlib

TRAILER = struct.Struct('<I')


def seal(body):
    return body + TRAILER.pack(zlib.crc32(body))


def open_body(packet):
    if len(packet) < TRAILER.size:
        raise ValueError('short trailer')
    body = packet[:-TRAILER.size]
    stored, = TRAILER.unpack(packet[-TRAILER.size:])
    if stored != zlib.crc32(body):
        raise ValueError('transport checksum mismatch')
    return body
