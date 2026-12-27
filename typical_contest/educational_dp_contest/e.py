N, W = map(int, input().split())
INF = W
dp = {0: 0}

for _ in range(N):
    w, v = map(int, input().split())
    ndp = dp.copy()
    for prev_v in dp.keys():
        if dp[prev_v] + w <= W:
            ndp[prev_v + v] = min(ndp.get(prev_v + v, INF), dp[prev_v] + w)
    dp = ndp

print(max(dp.keys()))
