INF = float("inf")

n, k = map(int, input().split())
h_list = [0] + list(map(int, input().split()))

dp = [INF] * (n + 1)
dp[1] = 0

for i in range(1, n + 1):
    for j in range(max(1, i - k), i):
        dp[i] = min(dp[i], dp[j] + abs(h_list[i] - h_list[j]))

print(dp[n])
