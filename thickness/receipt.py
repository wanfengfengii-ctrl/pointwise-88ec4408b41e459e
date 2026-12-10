from dataclasses import dataclass
from typing import Optional

from .locator import first_peak


@dataclass(frozen=True)
class Receipt:
    status: str
    cells: tuple
    peak: Optional[int]

    @classmethod
    def accepted(cls, cells):
        return cls('OK', cells, first_peak(cells))

    @classmethod
    def rejected(cls):
        return cls('BAD_LINE', (), None)

    def as_dict(self):
        return dict(status=self.status, cells=list(self.cells), peak=self.peak)
