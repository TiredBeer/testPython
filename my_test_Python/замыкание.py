def outer(x):
    def inner(y):
        return x + y  # x берётся из outer

    return inner


f = outer(10)  # при вызове outer создаётся замыкание, "запоминающее" x=10
print(f(5))  # 15  (10 + 5)


def a(w):
    def b(x):
        def c(y):
            return w + x + y

        return c

    return b


f = a(1)(2)  # f — это функция c с w=1, x=2
print(f(3))  # 6


def make_power(exp):
    def power(x):
        return x ** exp

    return power


square = make_power(2)
cube = make_power(3)
print(square(5))  # 25
print(cube(2))  # 8



def counter():
    count = 0
    def inc():
        nonlocal count
        count += 1
        return count
    return inc

c = counter()
print(c())  # 1
print(c())  # 2
print(c())  # 3
