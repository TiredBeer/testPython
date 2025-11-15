class MyRange(object):
    def __init__(self, start, stop):
        self.start = start
        self.current = start
        self.stop = stop

    def __iter__(self):
        return self

    def __next__(self):
        if self.current + 1 >= self.stop:
            raise StopIteration
        elif self.current == self.start:
            self.current += 1
            return self.start
        else:
            self.current += 1
            return self.current



for i in MyRange(1, 10):
    print(i)