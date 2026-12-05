triangle = [[int(i) for i in input().split()] for _ in range(0, 15)]
dp = [[0 for _ in range(0, j + 1)] for j in range(0, 15)]
for i in range(0, 15):
    for j in range(0, i + 1):
        dp[i][j] += triangle[i][j]
    if i < 14:
        for j in range(0, i + 1):
            dp[i + 1][j] = max(dp[i + 1][j], dp[i][j])
            dp[i + 1][j + 1] = max(dp[i + 1][j + 1], dp[i][j])

mmax = 0
for i in dp[14]:
   mmax = max(mmax, i) 
print(mmax)


