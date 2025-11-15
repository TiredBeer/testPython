class Animal:
    species = "Generic"

    @classmethod
    def describe(cls):
        print(f"This is a {cls.species}")


class Dog(Animal):
    species = "DogG"


d = Dog()
d.describe()
