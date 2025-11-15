x = 42
def foo():
    y = 100
    print(locals())  # {'y': 100}

foo()
print(globals())  # покажет все глобальные переменные, включая 'x'
