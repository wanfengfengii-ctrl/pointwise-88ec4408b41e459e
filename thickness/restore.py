from .reader_meter import Record


def original(parcel):
    record = Record(parcel.bank)
    values = parcel.values
    if parcel.lost:
        missing = (record.total - sum(values)) & 65535
        for i in range(len(values) + 1):
            candidate = values[:i] + (missing,) + values[i:]
            if record.accepts(candidate):
                return candidate
    elif record.accepts(values):
        return values
    raise ValueError('no matching line')
