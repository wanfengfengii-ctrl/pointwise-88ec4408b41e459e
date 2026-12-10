from .fifo import drain
from .gateway import frame
from .head import Head
from .scanner import Scan


def capture(values, drop=None):
    scan = Scan()
    for value in values:
        scan.tick(value)
    head = Head()
    cells = head.expose(scan)
    delivery = drain(cells, drop)
    return frame(head.bank.read(), delivery)
