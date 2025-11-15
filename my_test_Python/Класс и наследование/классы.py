class MyClass:
    def __new__(cls, x):
        print(f"__new__ получил: {x}")
        instance = super().__new__(cls)
        return instance

    def __init__(self, x):
        print(f"__init__ получил: {x}")
        self.x = x


obj = MyClass("Привет")

