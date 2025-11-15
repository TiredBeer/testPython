import random
import time
from functools import wraps


def retry(dely, count):
    def decorator(func):
        @wraps(func)
        def wrapper(arg):
            f = False
            for i in range(count):
                try:
                    func(arg)
                    f = True
                    break
                except Exception as e:
                    print(f'всосали {i}')
                    time.sleep(dely)
            if f:
                return "ес, хоть раз взлелело"
            else:
                return "воссали все поптыки"
        return wrapper
    return decorator


@retry(dely=0.5, count=3)
def kek(n):
    if random.random() < 0.7:
        print("победа")
    else:
        raise IndexError()


print((kek(3)))

# def retry(times, delay):
#     def decorator(func):
#         @wraps(func)
#         def wrapper(*args, **kwargs):
#             last_exc = None
#             for attempt in range(1, times + 1):
#                 try:
#                     return func(*args, **kwargs)
#                 except Exception as e:
#                     last_exc = e
#                     print(f"Попытка {attempt} не удалась: {e}")
#                     time.sleep(delay)
#             raise last_exc
#         return wrapper
#     return decorator
#
# def unstable_task(x):
#     if random.random() < 0.7:
#         raise RuntimeError(f"Ошибка в задаче с {x}")
#     return f"Успех: {x}"
#
# wrapped_task = retry(3, 1)(unstable_task)
# print(wrapped_task(2))
