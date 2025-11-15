class Decorator:
    def __init__(self, cls):
        print(f"Оборачиваем {cls.__name__}")
        self.cls = cls

    def __call__(self, *args, **kwargs):
        print("Создание экземпляра")
        return self.cls(*args, **kwargs)

@Decorator
class A:
    def __init__(self):
        print("A.__init__")

a = A()
# Оборачиваем A
# Создание экземпляра
# A.__init__
