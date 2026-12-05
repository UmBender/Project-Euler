index = 1
a, b = 1, 1
while (len(str(a)) < 1000):
    index += 1
    a, b = b, a + b
print(index)
