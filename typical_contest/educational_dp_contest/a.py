n = int(input())
h_list = list(map(int, input().split()))

INF = float("inf")
dp = [INF] * (n + 1)
dp[1] = 0

for i in range(2, n + 1):
    dp[i] = min(
        dp[i - 1] + abs(h_list[i - 1] - h_list[i - 2]),
        dp[i - 2] + abs(h_list[i - 1] - h_list[i - 3]),
    )

print(dp[n])
