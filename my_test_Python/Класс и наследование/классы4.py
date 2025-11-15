class A:
    __slots__ = ('x', 'y')

    # def __init__(self):
    #     self.z = 2
    # если написать это то заработает


a = A()
a.x = 1



class B:
    pass
v = B()
B.new_static_field = "Привет, я статическое!"
print(v.new_static_field)
print(B.new_static_field)

a = B()
print(a.new_static_field)

# Как вариант добавление сатического поля
setattr(A, "version", 3.14)
print(A.version)  # 3.14
print(A.__dict__)
print()


class С:
    pass

a = С()
setattr(a, 'x', 1)   # создаёт поле x
print(a.__dict__)
