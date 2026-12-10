from .capture import capture
from .cut_slip import format_slip
from .fixtures import A, submit
from .station import Station


def main():
    station = Station()
    packet = capture(A, 0)
    bad = submit(station, packet[:-1])
    good = submit(station, packet, 1)
    print(format_slip(bad))
    print(format_slip(good))
    return int((bad.status, bad.cells, bad.peak, good.status, good.cells, good.peak)
               != ('BAD_LINE', (), None, 'OK', A, 2))


if __name__ == '__main__':
    raise SystemExit(main())
