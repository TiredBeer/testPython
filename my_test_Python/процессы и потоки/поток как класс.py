import threading
import time


class MyThread(threading.Thread):
    def __init__(self, name, repeat=3, delay=0.5):
        super().__init__()
        self.name = name
        self.repeat = repeat
        self.delay = delay

    def run(self):
        for i in range(self.repeat):
            print(f"{self.name}: шаг {i}")
            time.sleep(self.delay)


# Создаём и запускаем потоки
t1 = MyThread(name="Поток A", repeat=5, delay=0.3)
t2 = MyThread(name="Поток B", repeat=3, delay=0.7)

t1.start()
t2.start()

t1.join()
t2.join()

print("Все потоки завершены.")
