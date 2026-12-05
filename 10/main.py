primes = [2, 3, 5, 7, 11]

limit = 2_000_000
actual = 13
while (actual < limit):
    isPrime = True
    for p in primes:
        if(actual % p == 0):
            isPrime = False
            break
        if (p * p > actual):
            break
    if (isPrime):
        print(actual)
        primes.append(actual)
    actual += 2
print(sum(primes))

