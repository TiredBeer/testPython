# Краткая сводка по типам из модуля typing с примерами

from typing import Optional, Literal, TypedDict, Callable, TypeVar, Generic

# 1. Optional[T] = Union[T, None]
#    Значение может быть типа T или None.
age: Optional[int] = None
age = 30  # OK

# 2. Literal[...] = конкретные константы
#    Допустимые значения точно совпадают с перечисленными.
Status = Literal["ok", "error", "pending"]
status1: Status = "ok"


# status2: Status = "wait"  # Ошибка линтера: "wait" не входит в Literal

# 3. TypedDict = определение "строго типизированного" dict
class UserInfo(TypedDict):
    name: str
    age: int
    email: str


user: UserInfo = {
    "name": "Анна",
    "age": 25,
    "email": "anna@example.com"
}
name = user["name"]

# user2: UserInfo = {"name": "Пётр", "age": 30}  # Ошибка: пропущен ключ "email"

# 4. Callable[[Arg1Type, Arg2Type, ...], ReturnType]
#    Тип функции/колбэка по аргументам и возвращаемому значению.
def add(a: int, b: int) -> int:
    return a + b


fn: Callable[[int, int], int] = add
result: int = fn(2, 3)  # result = 5

# 5. Дженерики через TypeVar и Generic
T = TypeVar("T")  # универсальный параметр типа


def identity(x: T) -> T:
    return x


val_int: int = identity(10)
val_str: str = identity("hello")


class Box(Generic[T]):
    def __init__(self, value: T) -> None:
        self.value: T = value

    def get(self) -> T:
        return self.value

    def set(self, new_value: T) -> None:
        self.value = new_value


int_box: Box[int] = Box(5)
s: int = int_box.get()  # s = 5
# int_box.set("str")  # Ошибка линтера: "str" не соответствует T=int

# 6. Пример списка с ограничением типа (Generic на встроенных коллекциях, Python 3.9+)
nums: list[int] = [1, 2, 3]
# nums.append("hello")  # Ошибка линтера: "hello" не int
