N, W = map(int, input().split())
dp = [dict() for _ in range(N + 1)]
dp[0][0] = 0

for i in range(1, N + 1):
    w, v = map(int, input().split())
    for cur_w in dp[i - 1].keys():
        dp[i][cur_w] = max(dp[i].get(cur_w, 0), dp[i - 1][cur_w])
        if cur_w + w <= W:
            dp[i][cur_w + w] = max(dp[i].get(cur_w + w, 0), dp[i - 1][cur_w] + v)

print(max(dp[N].values()))
