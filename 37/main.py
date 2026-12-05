MAXN = 1_000_000
spf = [0] * MAXN
primes = []

for i in range(2, MAXN):
    if (spf[i] == 0):
        spf[i] = i
        primes.append(i)
    for j in primes:
        if (i * j >= MAXN):
            break
        spf[i * j] = i



def isPrime(n: str) -> bool:
    n = int(n)
    return spf[n] == n
    


total = 0
def check(prime):
    okay = True
    sp = str(prime)
    global total

    for i in range(1, len(sp)):
        if (not isPrime(sp[:i])):
            okay = False
            break
    for i in range(0, len(sp)):
        if (not isPrime(sp[i:])):
            okay = False
            break
    if (okay):
        print(prime)
        total += prime




for i in primes:
    if (i < 10):
        continue
    check(i)
print(total)
