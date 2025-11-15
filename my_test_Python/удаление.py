class A:
    def __init__(self):
        self.x = object()




a = A()
del a.x




a = 42

def remove_a():
    global a   # сообщаем, что внутри функции a — это та самая глобальная переменная
    del a      # удаляем её из globals()

print(a)  # выведет 42
remove_a()
print(a)  # здесь уже будет NameError, потому что a удалена
