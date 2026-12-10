from .samples import CELLS


def status_byte(lost):
    return 0x80 if lost else 0


def read_status(byte, count):
    if byte not in (0, 0x80):
        raise ValueError('unknown FIFO status')
    lost = bool(byte)
    if count != CELLS - int(lost):
        raise ValueError('FIFO count differs from status')
    return lost
