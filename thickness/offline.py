import json
import sys

from .station import Station


def read_one(source, chunk=64):
    station = Station()
    while True:
        part = source.read(chunk)
        if not part:
            break
        station.feed(part)
    return station.end()


if __name__ == '__main__':
    print(json.dumps(read_one(sys.stdin.buffer).as_dict()))
