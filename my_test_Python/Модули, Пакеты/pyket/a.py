print("global a")


class A:
    pass
aa = 33

if __name__ == "__main__":
    print("from __main__ a")
else:
    print("from module a")