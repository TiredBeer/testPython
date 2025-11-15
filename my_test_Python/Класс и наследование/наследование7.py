class A:
    def __init__(self, a):
        self.a = a
    def method(self):
        print("A.method" + self.a)

class B(A):
    def __init__(self, a):
        super().__init__(a)
        self.a = a
    def method(self):
        print("B.method" + self.a)
        super().method()

class C(A):
    def __init__(self, v):
        super().__init__(v)
        self.v = v
    def method(self):
        print("C.method" + self.v)
        super().method()

class D(B, C):
    def __init__(self, a):
        super().__init__(a)
        self.a = a
    def method(self):
        print("D.method" + self.a)


d = D("kek")
print(D.mro())
C.method(d)
print()
print("\nMRO (Method Resolution Order) для класса D:")
for cls in D.mro():
    print(cls.__name__)
print()
super(C, d).method() # так нельзя, будет вызван метод из A. super(cls, obj) начинает поиск после cls в цепочке obj.__class__.mro()
