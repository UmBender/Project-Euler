prime_factors = []
a = 600851475143
prime = 2
while (a > 1):
    if (a % prime == 0):
        prime_factors.append(prime)
        while (a % prime == 0):
            a //= prime
    print(f"a: {a}, prime: {prime}")
    prime += 1

prime_factors = sorted(prime_factors)
print(prime_factors)
print(prime_factors[-1])
