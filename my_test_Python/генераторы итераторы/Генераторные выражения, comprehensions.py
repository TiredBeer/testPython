g = (x * 2 for x in range(1, 5))
l = [x * 2 for x in range(1, 5)]
print(g)
print(l)
print(list(str(i) + str(j) for i in range(1, 3) for j in range(6, 8)))