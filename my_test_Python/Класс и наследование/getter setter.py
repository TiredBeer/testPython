class A:
    def __init__(self, name):
        self.name = name

    @property
    def name(self):
        print("getter called")
        return self._name

    @name.setter
    def name(self, name):
        print("setter called")
        if len(name) == 0:
            raise ValueError("Имя не может быть длины 0")
        self._name = name

a = A("aboba")
a.name = "зелебоба"
print(a.name)



