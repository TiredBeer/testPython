import types
import functools


def log_methods(cls):
    for attr_name, attr_value in cls.__dict__.items():
        if isinstance(attr_value, types.FunctionType):
            # Оборачиваем метод
            original_method = attr_value
            @functools.wraps(original_method)
            def wrapped(self, *args, __method=original_method, **kwargs):
                print(
                    f"[LOG] Calling {cls.__name__}.{__method.__name__} with args={args}, kwargs={kwargs}")
                result = __method(self, *args, **kwargs)
                print(
                    f"[LOG] {cls.__name__}.{__method.__name__} returned {result!r}\n")
                return result

            setattr(cls, attr_name, wrapped)
    return cls


@log_methods
class Calculator:
    def add(self, x, y):
        return x + y

    def mul(self, x, y):
        return x * y


calc = Calculator()
calc.add(2, 3)
calc.mul(4, 5)
