MAXN = 10_000_000 + 100
spf = [0] * MAXN
primes = []
used = set()
calculated = [False] * MAXN
acc = 0
    
 
for i in range(2, MAXN):
    if (spf[i] == 0):
        spf[i] = i
        primes.append(i)
    for j in primes:
        if (i * j >= MAXN):
            break
        spf[i * j] = j

def isCycle(value): 
    global acc
    temp = str(value)
    if (calculated[value]):
        return

    allPoss = [(temp[i:] + temp[:i] ) for i in range(len(temp))]
    allPrimes = True
    for i in allPoss:
        actual = int(i)
        if (spf[actual] != actual):
            allPrimes = False
            break
    
    if (not allPrimes):
        for i in allPoss:
            calculated[int(i)] = True
        return
    
    for i in allPoss:
        actual = int(i)
        if (actual <= 1_000_000 and not calculated[actual]):
            print(actual)
            acc +=1
        calculated[actual] = True
   
for i in range(2, 1_000_000):
    isCycle(i)
print(acc)

    

