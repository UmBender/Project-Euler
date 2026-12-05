N = 20 
dp = [[ 0 for _ in range(0, N + 1)] for _ in range(0, N + 1)]
dp[0][0] = 1

for i in range(0, N + 1):
    for j in range(0, N + 1):
        if (j + 1 <= N):
            dp[i][j + 1] += dp[i][j]
        if (i + 1 <= N):
            dp[i + 1][j] += dp[i][j]
print(dp[N][N])


