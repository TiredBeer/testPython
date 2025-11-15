from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Person:
    name: str
    age: int
    email: Optional[str] = None
    tags: List[str] = field(default_factory=list)

    def greet(self) -> str:
        return f"Привет, меня зовут {self.name} и мне {self.age} лет."


p1 = Person(name="Иван", age=30, email="ivan@example.com")
p2 = Person(name="Мария", age=25)

print(p1.name)
print(p2.email)

p2.age = 26
print(p1)
print(p1.greet())

# 5. Сравнение экземпляров (оператор == проверяет по полям)
p3 = Person(name="Иван", age=30, email="ivan@example.com")
print(p1 == p3)  # True


# 6. Если нужен неизменяемый класс, используем frozen=True
@dataclass(frozen=True)
class Point:
    x: float
    y: float


pt = Point(1.0, 2.0)
