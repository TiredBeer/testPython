import socket
from contextlib import AbstractContextManager

class SocketContext(AbstractContextManager):
    def __init__(self, host, port):
        self.host = host
        self.port = port
        self.sock = None

    def __enter__(self):
        self.sock = socket.socket()
        self.sock.connect((self.host, self.port))
        print("Соединение установлено")
        return self.sock  # передаём сокет в блок with

    def __exit__(self, exc_type, exc_value, traceback):
        print("Закрываем сокет")
        if self.sock:
            self.sock.close()
        if exc_type:
            print(f"Произошла ошибка: {exc_value}")
        # Возвращаем False, чтобы ошибка не подавлялась
        return False
