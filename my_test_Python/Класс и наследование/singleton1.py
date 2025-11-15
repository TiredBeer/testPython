class Singleton:
    _instance = None  # статическая переменная

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            print("Создаём новый экземпляр")
            cls._instance = super().__new__(cls)
        else:
            print("Возвращаем уже существующий экземпляр")
        return cls._instance

    def __init__(self, mame):
        self.mame = mame
        print("Вызван __init__")


a = Singleton("ачко")
print(a.mame)
b = Singleton("член")
print(a.mame)
print(b.mame)
print(a == b)
print(a is b)

