class Animal:
    def speak(self):
        print("Животное издает звук" + " " + self.name)

    def __init__(self):
        self.name = "животное"

class Dog(Animal):
    def speak(self):
        print("Собака лает" + " " + self.name)

    def __init__(self):
        super().__init__()
        self.name = "Пес"

dog = Dog()
Animal.speak(dog)
