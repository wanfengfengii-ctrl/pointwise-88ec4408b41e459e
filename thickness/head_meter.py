"""采集头侧的 12 字节随线锁存记录。

锁存区在 TL 交件中固定占偏移 3..14 共 12 字节，采集头在原线完整时写入，
复核台仅凭交件中的同一份记录复原原序。记录布局（小端）：

* ``<I`` total：原线 128 个计数的精确总和（最大 128*65535 < 2**24）。
  漏样时用它减去实收点总和，即可唯一还原被 FIFO 漏掉的那个完整样点值；
  未漏样时它是整条线的总和校验。
* ``<Q`` digest：对按走料顺序打包的 128 个小端计数计算的 64 位
  FNV-1a 顺序指纹。它对任意位置调换/插入都敏感，用于在至多 128 个
  插入位置候选中锁定唯一原序，并拒绝与锁存记录不对应的交件。

旧记录只用 ``总和低16位 / 异或 / 一阶位置矩 / CRC32`` 四个弱度量，
事故中的两条旋转线恰好让四项全部相撞（连 CRC32 都被构造碰撞），
于是两条不同原线的整份 TL 交件字节完全相同，复核台只能把 B 线
误复原成 A 线。新记录用宽位顺序指纹消除该歧义。
"""

import struct

from .samples import pack

#: 锁存记录的线上布局，定长 12 字节。
RECORD = struct.Struct('<IQ')

_MASK64 = (1 << 64) - 1
_FNV_OFFSET = 0xCBF29CE484222325
_FNV_PRIME = 0x100000001B3


def fingerprint(cells):
    """返回完整有序点列的 64 位顺序指纹。

    输入必须是按走料顺序的无符号 16 位计数（长度 128 或其候选复原）。
    逐字节 FNV-1a，因此字节顺序（即走料顺序）改变必然改变摘要。
    """
    digest = _FNV_OFFSET
    for byte in pack(cells):
        digest ^= byte
        digest = (digest * _FNV_PRIME) & _MASK64
    return digest


def measure(cells):
    """把一条完整原线度量为 12 字节锁存镜像。"""
    return RECORD.pack(sum(cells), fingerprint(cells))
