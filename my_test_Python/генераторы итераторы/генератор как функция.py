def generator(start, stop, step):
    current = start
    while current < stop:
        yield current
        current += step

for i in generator(1, 8, 2):
    print(i)
print()
gen = generator(1, 3, 1)
print(next(gen))
print(next(gen))
# print(next(gen)) StopIteration
