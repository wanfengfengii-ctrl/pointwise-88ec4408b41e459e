from .samples import CELLS, word


class Scan:
    def __init__(self):
        self._cells = []

    def tick(self, value):
        if len(self._cells) == CELLS:
            raise ValueError('line full')
        self._cells.append(word(value))

    def snapshot(self):
        if len(self._cells) != CELLS:
            raise ValueError('line incomplete')
        return tuple(self._cells)
