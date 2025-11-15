class MyError1(Exception):
    '''моя ошибка'''
    pass


class MyError2(Exception):
    '''моя ошибка'''
    def __init__(self, massage=None):
        super().__init__(massage)



try:
    raise MyError1()
except IndexError:
    print("IndexError")
except MyError1:
    print("MyError")
finally:
    print("finally")
print()

try:
    raise MyError2("сообщение в super")
except MyError2 as e:
    print(e) # потому что передали в супер
    print("Поймали MyError2")
