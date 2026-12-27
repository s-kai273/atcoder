n = int(input())
hp_list = [(0, 0, 0)] + list()

for _ in range(n):
    a, b, c = map(int, input().split())
    hp_list.append((a, b, c))

dp = [[0] * 3 for _ in range(n + 1)]

for i in range(1, n + 1):
    dp[i][0] = hp_list[i][0] + max(dp[i - 1][1], dp[i - 1][2])
    dp[i][1] = hp_list[i][1] + max(dp[i - 1][2], dp[i - 1][0])
    dp[i][2] = hp_list[i][2] + max(dp[i - 1][0], dp[i - 1][1])

print(max(dp[n]))
