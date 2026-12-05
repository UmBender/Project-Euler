sumDivisors = [0 for i in range(0, 30001)]

def calcSum(n):
    sumDivisors[n] = 1
    for j in range(2, n - 1):
        if (j * j == n):
            sumDivisors[n] += j
            break
        if (j * j > n):
            break
        if (n % j == 0):
            sumDivisors[n] += j
            sumDivisors[n] += n // j

for i in range(2, 30001):
    calcSum(i)

acc = 0
for i in range(1, 10000):
    sd = sumDivisors[i]
    if (i == sumDivisors[sd] and i != sd):
        acc += i
print(acc)

