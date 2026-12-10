"""复核台侧的锁存记录读取与候选原线校验。

与 ``head_meter`` 使用同一份 12 字节布局和同一个顺序指纹，
保证采集头锁存的原线信息能被复核台逐候选核对。
"""

from .head_meter import RECORD, fingerprint
from .samples import CELLS


class Record:
    def __init__(self, image):
        self.total, self.digest = RECORD.unpack(image)

    def accepts(self, cells):
        if len(cells) != CELLS:
            return False
        if sum(cells) != self.total:
            return False
        return fingerprint(cells) == self.digest
