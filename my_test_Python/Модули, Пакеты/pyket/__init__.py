__all__ = ['a', 'b']
print("__init__")


class I:
    pass


if __name__ == "__main__":
    print("from __main__ __init__")
else:
    print("from module __init__")