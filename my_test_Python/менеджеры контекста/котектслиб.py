from contextlib import contextmanager

@contextmanager
def kek():
    print("Вход в контекст")
    try:
        yield [1, 2, 3]
    except IndexError:
        print("IndexError")
    finally:
        print("очистили ресурсы")

with kek():
    raise IndexError("")
    pass
print()



@contextmanager
def my_context():
    print("Вход в контекст")
    try:
        yield
    finally:
        print("Выход из контекста")


with my_context():
    pass


# import socket
# from contextlib import contextmanager
#
# @contextmanager
# def socket_context(host, port):
#     s = socket.socket()
#     try:
#         s.connect((host, port))
#         print("Соединение установлено")
#         yield s  # Передаём сокет в блок with
#     except Exception as e:
#         print(f"Ошибка при работе с сокетом: {e}")
#     finally:
#         print("Закрываем сокет")
#         s.close()
