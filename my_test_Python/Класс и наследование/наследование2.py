class A:
    def fly(self):
        print("привет из A")


class B:
    def fly(self):
        print("Привет из B")


class С(A, B):
    pass


class C_rev(B, A):
    pass


с = С()
с.fly()

rev_c = C_rev()
rev_c.fly()
