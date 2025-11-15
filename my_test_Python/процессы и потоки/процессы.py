from multiprocessing import Process
import time


def task(name, repeat=3, delay=0.5):
    for i in range(repeat):
        print(f"{name}: шаг {i}")
        time.sleep(delay)


if __name__ == '__main__':
    p1 = Process(target=task, args=("Процесс A",),
                 kwargs={'repeat': 5, 'delay': 0.3})
    p2 = Process(target=task, args=("Процесс B",),
                 kwargs={'repeat': 3, 'delay': 0.7})

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print("Все процессы завершены.")
