def singleton(cls):
    instances = {}

    def get_instance(*args, **kwargs):
        if cls not in instances:
            print("Создаём новый экземпляр")
            instances[cls] = cls(*args, **kwargs)
        else:
            print("Возвращаем уже существующий экземпляр")
        return instances[cls]

    return get_instance


@singleton
class MyClass:
    def __init__(self, name):
        print("Вызван __init__")
        self.name = name


a = MyClass("ачко")
b = MyClass("член")

print(a.name)  # член — если не защищать от переинициализации
print(b.name)  # член
print(a is b)  # True
