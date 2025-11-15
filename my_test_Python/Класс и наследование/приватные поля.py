class MyClass:
    def __init__(self, x, secret_x, mega_secret_x):
        self.x = x
        self._secret_x = secret_x
        self.__mega_secret_x = mega_secret_x


a = MyClass(10, 20, 30)
print(a.x)
print(a._secret_x) # ругается
# print(a.__mega_secret_x) ТАК НЕЛЬЗЯ
print(a._MyClass__mega_secret_x) # можно так, но точно не нужно
