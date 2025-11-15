def cahing(f):
    d = {}
    def wrapper(args):
        if args not in d:
            d[args] = f(args)
        return d[args]
    return wrapper


def add(a, b):
    return a + b


g = cahing(add)
print(cahing())

