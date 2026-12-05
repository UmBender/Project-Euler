
N = 1_000_000_00 + 100
dp = {}
dp[0] = 0
dp[1] = 0


def calc(n):
    if (n in dp):
        return dp[n]
    next = n // 2 if n % 2 == 0 else 3 * n + 1
    dp[n] = calc(next) + 1
    return dp[n]


target = 0
mmax = 0
for i in range(1, 1_000_000 + 1):
    print(f"i({i}): {calc(i)}")
    if (calc(i) > mmax):
        mmax = calc(i)
        target = i

print(calc(target))
print(mmax)
print(target)
