from typing import NamedTuple, Optional


class Person(NamedTuple):
    name: str
    age: int
    email: str | None = None  # необязательное поле с дефолтом


p1 = Person(name="Иван", age=30, email="ivan@example.com")
p2 = Person(name="Мария", age=25)  # email=None

print(p1.name)
print(p1.age)
print(p2.email)

print(p1._fields)
print(p1._asdict())  # OrderedDict([('name', 'Иван'), ('age', 30), ('email', 'ivan@example.com')])
p3 = p1._replace(age=31)  # возвращает новый экземпляр с изменённым age
print(p3)
