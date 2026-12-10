from dataclasses import dataclass

from . import header, integrity, samples, status


@dataclass(frozen=True)
class Parcel:
    bank: bytes
    values: tuple
    lost: bool

    @classmethod
    def read(cls, wire):
        body = integrity.open_body(wire)
        count, bank = header.decode(body)
        lost = status.read_status(body[-1], count)
        return cls(bank, samples.unpack(body[header.PREFIX.size:-1]), lost)
