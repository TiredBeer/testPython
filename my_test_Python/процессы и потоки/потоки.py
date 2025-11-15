import threading
import time

def task(name, repeat=3, delay=0.5):
    for i in range(repeat):
        print(f"{name}: шаг {i}")
        time.sleep(delay)

# Создаем потоки с аргументами
t1 = threading.Thread(target=task, args=("Поток A",), kwargs={'repeat': 5, 'delay': 0.3})
t2 = threading.Thread(target=task, args=("Поток B",), kwargs={'repeat': 3, 'delay': 0.7})

# Запускаем потоки
t1.start()
t2.start()

# Ждём завершения
t1.join()
t2.join()

print("Все потоки завершены.")
