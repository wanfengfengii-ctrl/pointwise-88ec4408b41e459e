from itertools import groupby


def format_slip(receipt):
    if receipt.peak is None:
        return f'{receipt.status} cells={len(receipt.cells)} peak=none'
    runs = []
    for value, group in groupby(receipt.cells):
        count = sum(1 for _ in group)
        runs.append(str(value) if count == 1 else f'{value}*{count}')
    return f'{receipt.status} cells={",".join(runs)} peak={receipt.peak}'
