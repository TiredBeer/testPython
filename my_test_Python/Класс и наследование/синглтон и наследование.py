class Singleton:
    _instances = {}

    def __new__(cls, *args, **kwargs):
        if cls not in cls._instances:
            print(f"Создание нового экземпляра {cls.__name__}")
            cls._instances[cls] = super().__new__(cls)
        return cls._instances[cls]

class Config(Singleton):
    def __init__(self):
        self.name = "Config"

class Cache(Singleton):
    def __init__(self):
        self.name = "Cache"


cfg = Config()
cache = Cache()

print(cfg is cache)
