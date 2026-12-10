from . import header, integrity, samples, status


def frame(latch_image, delivery):
    prefix = header.encode(len(delivery.values), latch_image)
    tail = bytes([status.status_byte(delivery.lost)])
    return integrity.seal(prefix + samples.pack(delivery.values) + tail)
