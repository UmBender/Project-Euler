MAXN = 200

dp = [0] * (MAXN + 1)
coinTypes = [1, 2, 5, 10, 20, 50, 100, 200]
dp[0] = 1
for coin in coinTypes:
    for j in range(0, MAXN):
        if (j + coin > MAXN):
            break
        dp[j + coin] += dp[j]
print(dp[200])
