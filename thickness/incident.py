from .capture import capture
from .cut_slip import format_slip
from .fixtures import A, B, submit
from .station import Station


def main():
    desk = Station()
    first = submit(desk, capture(A, 0))
    second = submit(desk, capture(B, 3))
    print('A', format_slip(first))
    print('B', format_slip(second))
    if first.cells == A and first.peak == 2 and second.cells == A and second.peak == 2:
        print('PEAK_POSITION_MISMATCH')
        return 1
    return int((first.cells, first.peak, second.cells, second.peak) != (A, 2, B, 1))


if __name__ == '__main__':
    raise SystemExit(main())
