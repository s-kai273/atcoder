n = int(input())
p_list = [0.0] + list(map(float, input().split()))

dp = [[0.0] * (n + 1) for _ in range(n + 1)]
dp[0][0] = 1.0

for i in range(n):
    for j in range(n):
        if i < j:
            dp[i][j] = 0.0
            continue
        dp[i + 1][j] += dp[i][j] * (1 - p_list[i + 1])
        dp[i + 1][j + 1] += dp[i][j] * p_list[i + 1]

print(sum(dp[n][n // 2 + 1 :]))
