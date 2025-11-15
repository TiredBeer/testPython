print("global b")


class B:
    pass


if __name__ == "__main__":
    print("from __main__ b")
else:
    print("from module b")