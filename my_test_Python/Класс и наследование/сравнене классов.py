class A: pass
class B: pass

class C(A): pass


print(A == B)         # False
print(A is B)         # False
print(issubclass(B, A))  # False
print()
a = A()
b = B()
c = C()
print(issubclass(C, A))
print(issubclass(A, C))
print()
print(type(c) is A)
print(type(c) is C)
print(isinstance(c, A))
