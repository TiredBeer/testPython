try:
    a = 1 / 0
except IndexError:
    print("IndexError")
except ZeroDivisionError:
    print("ZeroDivisionError")
else:
    print("Не один из except не сработал")
finally:
    print("finally")

