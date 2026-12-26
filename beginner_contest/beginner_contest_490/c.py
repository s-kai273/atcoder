w = int(input())
s_list = [input() for _ in range(2)]

INF = float("inf")
dp = [[-INF] * 3 for _ in range(w + 1)]
dp[0][0] = 0

for i in range(1, w + 1):
    dp[i][0] = max(dp[i - 1][0], dp[i - 1][1], dp[i - 1][2])

    if s_list[0][i - 1] == ".":
        dp[i][1] = max(dp[i - 1][0], dp[i - 1][2]) + 1
    if s_list[1][i - 1] == ".":
        dp[i][2] = max(dp[i - 1][0], dp[i - 1][1]) + 1

print(max(dp[w]))
