from .samples import CELLS


def first_peak(cells):
    if len(cells) != CELLS:
        raise ValueError('cutting position requires a full line')
    return cells.index(max(cells))
