def generator(start, stop):
    current = start
    while current < stop:
        reset = yield current
        if reset is not None:
            current = reset - 1
        current += 1


def two_ranges(start, stop):
    yield from generator(start, stop)


g = two_ranges(0, 3)
print(next(g))
print(next(g))
print(g.send(-1))
print(next(g))
