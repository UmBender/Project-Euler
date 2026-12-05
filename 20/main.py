acc = 1
for i in range(1, 101):
    acc *= i
print(sum([int(i) for i in str(acc)]))
