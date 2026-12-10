import struct
import unittest
import zlib

from thickness.capture import capture
from thickness.fixtures import A, submit
from thickness.station import Station


def seal(body):
    return bytes(body) + struct.pack('<I', zlib.crc32(body))


class Normal(unittest.TestCase):
    def test_wire_and_cuts(self):
        for drop in (None, 0, 39):
            packet = capture(A, drop)
            delivered = A if drop is None else A[:drop] + A[drop + 1:]
            self.assertEqual(packet[:3], b'TL' + bytes([len(delivered)]))
            self.assertEqual(packet[15:-5], struct.pack('<%dH' % len(delivered), *delivered))
            self.assertEqual(packet[-5], 0 if drop is None else 128)
            self.assertEqual(packet, seal(packet[:-4]))
            desk = Station()
            for i in range(len(packet) + 1):
                self.assertIsNone(desk.feed(packet[:i]))
                self.assertIsNone(desk.feed(packet[i:]))
                receipt = desk.end()
                self.assertEqual((receipt.status, receipt.cells, receipt.peak), ('OK', A, 2))

    def test_bad_then_good(self):
        cells = (0, 1) + (0,) * 126
        wire = capture(cells)
        body = wire[:-4]
        alien_bank = capture((1, 0) + (0,) * 126)[3:15]
        damaged = [b'', wire[:-1], wire + b'!', wire[:-1] + bytes([wire[-1] ^ 1]),
                   seal(b'XX' + body[2:]), seal(body[:2] + b'\xff' + body[3:]),
                   seal(body[:-1] + b'\x80'), seal(body[:-1] + b'\x01'),
                   seal(body[:-2] + body[-1:]), seal(body[:3] + alien_bank + body[15:])]
        desk = Station()
        for item in damaged:
            bad = submit(desk, item, 1)
            self.assertEqual((bad.status, bad.cells, bad.peak), ('BAD_LINE', (), None))
            good = submit(desk, wire)
            self.assertEqual((good.cells, good.peak), (cells, 1))
