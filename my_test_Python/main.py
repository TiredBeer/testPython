def f(x):
    return x**2


a = f
a.kek = "kek"
print(a(2))
print(a.kek)