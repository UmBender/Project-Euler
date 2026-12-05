from itertools import permutations
divs = [0, 1, 2, 3, 5, 7, 11, 13, 17]
possi = "0123456789"
totalSum = 0

for perm in permutations(possi):
    actual = "".join(perm)
    okay = True
    for i in range(1, 8):
        actualSlice = actual[i:i+3]
        actualValue = int(actualSlice)

        if (actualValue % divs[i + 1] != 0):
            okay = False
            break
    if (okay):
        totalSum += int(actual)
print(totalSum)




