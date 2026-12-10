import json
import random
import subprocess
import sys
import unittest

from thickness.capture import capture
from thickness.fixtures import A, B, submit
from thickness.station import Station


class Recovery(unittest.TestCase):
    def test_independent_reader(self):
        for cells, drop in [(A, 0), (B, 3)]:
            result = subprocess.run([sys.executable, '-B', '-m', 'thickness.offline'],
                                    input=capture(cells, drop), stdout=subprocess.PIPE, check=True)
            self.assertEqual(json.loads(result.stdout), dict(status='OK', cells=list(cells),
                                                            peak=cells.index(max(cells))))

    def test_loss_and_budget(self):
        rng = random.Random(1729)
        lines = [tuple(rng.randrange(65536) for _ in range(128)), (65535,) * 128,
                 (0, 65535) * 64, (3,) * 61 + (1,) * 65 + (7, 3), A, B]
        desk = Station()
        for line in lines:
            for drop in [None, *range(128)]:
                with self.subTest(prefix=line[:4], drop=drop):
                    packet = capture(iter(line), drop)
                    count = 128 - int(drop is not None)
                    self.assertEqual(len(packet) - (3 + 2 * count + 1 + 4), 12)
                    receipt = submit(desk, packet)
                    self.assertEqual((receipt.status, receipt.cells, receipt.peak),
                                     ('OK', line, line.index(max(line))))
