INF = float("inf")

n = int(input())
h_list = [INF] + list(map(int, input().split()))

dp = [INF] * (n + 1)
dp[1] = 0

for i in range(2, n + 1):
    dp[i] = min(
        dp[i - 1] + abs(h_list[i] - h_list[i - 1]),
        dp[i - 2] + abs(h_list[i] - h_list[i - 2]),
    )

print(dp[n])
