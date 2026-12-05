LIMIT = 28123
abundantNumbers = []
def getDivisors(n: int) -> [int]:
    divs = [1]
    for i in range(2, n):
        if (i * i == n): 
            divs.append(i)
            break
        if (i * i > n):
            break
        if (n % i == 0):
            divs.append(i)
            divs.append(n // i)
    return divs

for i in range(1, LIMIT + 1):
    divs = getDivisors(i)
    iDivSum = sum(divs)
    if (iDivSum > i):
        abundantNumbers.append(i)


summable = [False for _ in range(0, LIMIT + 1)]


for i in range(0, len(abundantNumbers)):
    for j in range(0, len(abundantNumbers)):
        actual = abundantNumbers[i] + abundantNumbers[j]
        if (actual < len(summable)):
            summable[actual] = True

acc = sum(i if (not summable[i]) else 0 for i in range(0, len(summable)))
print(acc)



