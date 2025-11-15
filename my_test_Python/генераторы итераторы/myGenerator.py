class SimpleGenerator:
    def __init__(self, start, end):
        self.current = start
        self.end = end
        self._is_closed = False

    def __iter__(self):
        return self

    def __next__(self):
        if self._is_closed:
            raise StopIteration("Generator is closed")
        if self.current < self.end:
            value = self.current
            self.current += 1
            return value
        else:
            self.stop() # или raise StopIteration() напрямую
            raise StopIteration

    def send(self, value_sent):
        """
        Получает значение, отправленное в генератор.
        В этом простом примере мы можем его просто напечатать
        и затем продолжить как обычно (__next__).
        """
        if self._is_closed:
            raise StopIteration("Generator is closed")
        print(f"Получено значение: {value_sent}")
        # Логика обработки value_sent может быть здесь добавлена.
        # Например, можно изменить self.current или другое состояние.
        # Для простоты, продолжим как next()
        self.current = value_sent

    def throw(self, type, value=None, traceback=None):
        """
        Вызывает исключение в точке, где генератор был приостановлен.
        """
        if self._is_closed:
            raise StopIteration("Generator is closed")
        print(f"В генератор брошено исключение: {type}")
        self.close() # Обычно при throw генератор закрывается
        raise type(value).with_traceback(traceback)

    def close(self):
        """
        Закрывает генератор. Дальнейшие вызовы __next__ или send
        будут вызывать StopIteration.
        """
        print("Генератор закрывается.")
        self._is_closed = True
        # Здесь можно добавить логику очистки ресурсов, если необходимо

    def stop(self):
        """
        Метод для явной остановки генератора.
        В данном простом случае он просто вызывает close.
        """
        print("Генератор остановлен.")
        self.close()

# --- Пример использования ---
if __name__ == "__main__":
    gen = SimpleGenerator(1, 10)
    print(next(gen))
    print(next(gen))


    print("\n--- Использование send() ---")
    gen.send(6)
    print(next(gen))
    print(next(gen))

    print("\n--- Использование throw() ---")
    try:
        gen_for_throw = SimpleGenerator(5, 8)
        print(next(gen_for_throw)) # 5
        gen_for_throw.throw(ValueError, "Специальная ошибка")
    except ValueError as e:
        print(f"Перехвачено исключение из throw: {e}")
    except StopIteration:
        print("Итерация остановлена после throw")


    print("\n--- Использование close() ---")
    gen_close = SimpleGenerator(20, 23)
    print(next(gen_close))
    gen_close.close()


    print("\n--- Доведение до StopIteration ---")
    gen_stop = SimpleGenerator(1, 3)
    try:
        print(next(gen_stop)) # 1
        print(next(gen_stop)) # 2
        print(next(gen_stop)) # StopIteration
    except StopIteration:
        print("Итерация естественно завершена.")

    print("\n--- Явный вызов stop() ---")
    gen_explicit_stop = SimpleGenerator(50, 55)
    print(next(gen_explicit_stop))
    gen_explicit_stop.stop()
