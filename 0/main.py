#squares = [i * i for i in range(1, 538001)]
squares = [i * i for i in range(1, 6)]
acc = 0
for i in squares:
    acc += (i % 2) * i
print(acc)
