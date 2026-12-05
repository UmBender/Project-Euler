from collections import Counter
from itertools import permutations


limit = 100
sliced = "".join([chr(ord('1') + i) for i in range(0,7)])
print(sliced)

def isPandigital(n):
    sn = str(n)
    cnt = Counter(sn)
    if (len(cnt) != len(sn)):
        return False
    for i in range(ord('1'), ord('1') + len(sn)):
        if (cnt[chr(i)] != 1):
            return False
    return True

spf = [0] * limit
primes = []
for i in range(2, limit):
    if (spf[i] == 0):
        spf[i] = i
        primes.append(i)
    for j in primes:
        if (j * i >= limit):
            break
        spf[i * j] = j

mmax = 0


for i in range(1, len(sliced) + 1):
    print(sliced[:i])
    for p in permutations(sliced[:i]):
        np = int("".join(p))
        okay = True
        for i in range(2, np):
            if (i * i > np):
                break
            if (np % i == 0):
                okay = False
                break
        if (okay):
            mmax = max(np, mmax)
print(mmax)





