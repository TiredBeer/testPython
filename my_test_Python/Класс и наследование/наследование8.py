class A:
    def __new__(cls):
        print("A.__new__")
        return super().__new__(cls)

    def __init__(self):
        print("A.__init__")

class B(A):
    def __new__(cls):
        print("B.__new__")
        return super().__new__(cls)

    def __init__(self):
        print("B.__init__")
        super().__init__()

B()
