from functools import wraps
def my_decorator(func):
    '''log декоратор'''

    @wraps(func)
    def wrapper(*args, **kwargs):
        print("До вызова функции")
        result = func(*args, **kwargs)
        print("После вызова функции")
        return result
    return wrapper

@my_decorator
def say_hello():
    '''говорит привет'''
    print("Привет!")

say_hello()
