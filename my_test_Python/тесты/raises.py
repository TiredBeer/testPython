import pytest


def divide(a, b):
    return a / b


def div2(a, b):
    raise ZeroDivisionError("Division by zero")


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)


def test_div2():
    with pytest.raises(ZeroDivisionError, match="Division by zero"):
        div2(1, 0)
