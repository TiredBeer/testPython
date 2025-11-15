class A:
    def method(self):
        print("A.method")

class B(A):
    pass

class C(A):
    pass


class D(B, C):
    def method(self):
        print("D.method")
        super().method()

d = D()
d.method()

print("\nMRO (Method Resolution Order) для класса D:")
for cls in D.mro():
    print(cls.__name__)
