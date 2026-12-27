INF = float("inf")

n, k = map(int, input().split())
h_list = list(map(int, input().split()))

dp = [INF] * n
dp[0] = 0

for i in range(n):
    for j in range(max(0, i - k), i):
        dp[i] = min(dp[i], dp[j] + abs(h_list[i] - h_list[j]))

print(dp[n - 1])
