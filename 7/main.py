primes = [2, 3, 5, 7, 11]
actual = 13
while len(primes) < 10001:
    okay = True
    for i in primes:
        if (actual % i == 0):
            okay = False
            break 
    if (okay):
        primes.append(actual)
    actual += 2

print(len(primes))
print(primes[-1])
