class Flyer:
    def fly(self):
        print("Лечу")


class Swimmer:
    def swim(self):
        print("Плыву")


class Duck(Flyer, Swimmer):
    pass

print(Duck.mro())
