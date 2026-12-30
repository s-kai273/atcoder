MOD = 10**9 + 7
h, w = map(int, input().split())
a_list = [input() for _ in range(h)]

dp = [[0] * w for _ in range(h)]
dp[0][0] = 1

for i in range(h):
    for j in range(w):
        if i < h - 1 and a_list[i + 1][j] != "#":
            dp[i + 1][j] += dp[i][j]
            dp[i + 1][j] %= MOD
        if j < w - 1 and a_list[i][j + 1] != "#":
            dp[i][j + 1] += dp[i][j]
            dp[i][j + 1] %= MOD

print(dp[h - 1][w - 1])
