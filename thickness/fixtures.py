A = (31104, 30978, 33609, 28725) + (0,) * 124
B = (30978, 33609, 28725, 31104) + (0,) * 124


def submit(station, wire, width=7):
    for offset in range(0, len(wire), width):
        station.feed(wire[offset:offset + width])
    return station.end()
