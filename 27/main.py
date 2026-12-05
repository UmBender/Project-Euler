MAXN = 100_000_000
primes = []
spf = [0 for i in range(0, MAXN + 100)]

for i in range(2, MAXN):
    if (spf[i] == 0):
        spf[i] = i
        primes.append(i)
    for j in primes:
        if (i * j >= len(spf)):
            break
        spf[i * j] = j
        if (spf[i * j] == i):
            break



def calc(b, c, x):
    return x * x + b * x + c

def getLength(b, c):
    n = 0
    actual = calc(b, c, n)

    while (spf[actual] == actual):
        n += 1
        actual = calc(b, c, n)
    return n

maxB, maxC, maxP = 0, 0, 0
for b in range(-1000, 1001):
    for c in range(-1000, 1001):
        temp = getLength(b, c)
        if (temp > maxP):
            maxB, maxC, maxP = b, c, temp
print(maxB * maxC)



