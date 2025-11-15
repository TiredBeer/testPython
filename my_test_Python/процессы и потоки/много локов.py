import threading
import time
from collections import defaultdict

data = defaultdict(int)
locks = defaultdict(threading.Lock)

def safe_increment(key, times=10):
    for _ in range(times):
        with locks[key]:
            current = data[key]
            time.sleep(0.001)  # имитируем задержку
            data[key] = current + 1

threads = []

# Запускаем потоки, работающие с разными ключами
for k in ['a', 'b', 'c']:
    for _ in range(10):
        t = threading.Thread(target=safe_increment, args=(k,))
        t.start()
        threads.append(t)

for t in threads:
    t.join()

print(dict(data))
