class A:
    def method(self):
        print("A.method")

class B(A):
    def method(self):
        print("B.method")

class C(A):
    def method(self):
        print("C.method")


class D(B, C):
    def method(self):
        super().method()

d = D()
d.method()