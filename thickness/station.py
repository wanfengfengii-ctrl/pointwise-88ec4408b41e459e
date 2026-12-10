from .inlet import Inlet
from .parcel import Parcel
from .receipt import Receipt
from .restore import original


class Station:
    def __init__(self):
        self._inlet = Inlet()

    def feed(self, part):
        self._inlet.feed(part)

    def end(self):
        try:
            parcel = Parcel.read(self._inlet.close())
            return Receipt.accepted(original(parcel))
        except ValueError:
            return Receipt.rejected()
