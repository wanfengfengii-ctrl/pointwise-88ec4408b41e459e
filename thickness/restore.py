from .reader_meter import Record
from .samples import word


def original(parcel):
    """仅凭本线交件复原走料顺序的完整 128 点原线。

    未漏样时实收点即原线，直接与锁存记录核对。漏样时，锁存区的精确
    总和减去实收点总和就是被漏掉的那个无符号 16 位样点值；随后枚举
    它在 127 个实收点之间的全部 128 个插入格位，第一个通过锁存记录
    核对的候选即为原序。任何候选都不匹配则抛出 ValueError，由
    Station 在外部线末归为 BAD_LINE。
    """
    record = Record(parcel.bank)
    values = parcel.values
    if parcel.lost:
        missing = record.total - sum(values)
        # 漏去的是任意一个完整 u16 样点；锁存总和必须使差值落在该域内，
        # 否则这份交件不可能对应任何一条原线。
        word(missing)
        for i in range(len(values) + 1):
            candidate = values[:i] + (missing,) + values[i:]
            if record.accepts(candidate):
                return candidate
    elif record.accepts(values):
        return values
    raise ValueError('no matching line')
