from dataclasses import dataclass


@dataclass(frozen=True)
class Drain:
    values: tuple
    lost: bool


def drain(cells, drop=None):
    if drop is None:
        return Drain(cells, False)
    if type(drop) is not int or not 0 <= drop < len(cells):
        raise ValueError('drop outside line')
    return Drain(cells[:drop] + cells[drop + 1:], True)
