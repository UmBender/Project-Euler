limit = 1e7
divisors = [0 for _ in range(0, int(limit))]
spf = [0 for _ in range(0, int(limit))]  
primes = []


for i in range(2, int(limit)):
    if (spf[i]== 0):
        primes.append(i)
        spf[i] = i
    for j in primes:
        if j * i >= int(limit):
            break
        spf[j * i] = j
        if spf[i * j] == i:
            break


for p in primes:
    print(p)
for i in range(1, int(limit)):
    if i % 100000 == 0:
        print(f"{i // 100000}%")
        
    acc = 1
    actual = i
    while (actual > 1):
        divisor = spf[actual]
        cnt = 1
        while (actual % divisor == 0):
            cnt += 1
            actual //= divisor
        acc *= cnt
    divisors[i] = acc


mmax = 0
target = 0
for j in range(0, int(limit) - 1):
    actual = 0
    if (j + 1) % 2 == 0:
        actual = divisors[j] * divisors[(j + 1) // 2]
    else:
        actual = divisors[j // 2] * divisors[j + 1]
    mmax = max(mmax, actual)
    if (mmax > 500):
        target = (j * (j + 1))//2
        break
        
print(mmax)
print(target)
        

        
        


