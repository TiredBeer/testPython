class MyClass:
    x = "static"

    def __init__(self):
        self.x = "atib"


class A:
    __private_static = "секрет"  # статическое приватное поле

    def __init__(self):
        self.__private_instance = "тоже секрет"


a = A()
print(a._A__private_instance)  # из экземпляра
print(A._A__private_static)  # из класса
print()
a = MyClass()
print(a.x)
