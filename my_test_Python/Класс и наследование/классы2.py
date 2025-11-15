
class A:
    static_a = "static"

    def __init__(self, x):
        self.x = x


obj1 = A("obj1")
obj2 = A("obj2")
obj1.static_a = "изменил из объекта obj1" # ⛔️ ВАЖНО: это создаёт новый атрибут у obj1, НЕ меняет A.static_a
print(obj1.static_a)
print(obj2.static_a)
print()
A.static_a = "изменил как из класса"
print(obj1.static_a)
print(obj2.static_a)
print()
print(obj1.__dict__)
print(obj2.__dict__)
print("==============================")


class B:
    static_a = "static"


obj1 = B()
obj2 = B()

B.static_a = "изменил как из класса"
print(obj1.static_a)
print(obj2.static_a)
print()