N, W = map(int, input().split())
dp = {0: 0}

for _ in range(1, N + 1):
    w, v = map(int, input().split())
    ndp = dp.copy()
    for cur_w in dp.keys():
        if cur_w + w <= W:
            ndp[cur_w + w] = max(ndp.get(cur_w + w, 0), dp[cur_w] + v)
    dp = ndp

print(max(dp.values()))
