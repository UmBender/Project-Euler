facts = [1] * 10
for i in range(1, 10):
    facts[i] = facts[i - 1] * i

MMAX = 9
acc = facts[9]
while (acc >= MMAX):
    MMAX *= 9
    MMAX += 9
    acc += facts[9]

MMAX += 100
print(MMAX)
total = 0
for i in range(3, MMAX):
    acc = 0
    for j in str(i):
        acc += facts[ord(j) - ord('0')]
    if (i == acc):
        total += i
print(total)

    


