longest = 0
target = 0



for i in range(1, 1001):
    temp = i
    while (temp % 2 == 0):
        temp //= 2
    while (temp % 5 == 0):
        temp //= 5
    if (temp == 1):
        continue

    lastPosition = {}
    actual = 1
    lastPosition[actual] = 0
    pos = 1
    actual *= 10
    actual %= i
    while (not(actual in lastPosition)):
        lastPosition[actual] = pos
        actual *= 10
        actual %= i
        pos += 1

    actualLength = pos - lastPosition[actual]

    if (longest < actualLength):
        longest = actualLength
        target = i

    #print(f"div({i}): period({actualLength})")

print(longest)
print(target)
        




