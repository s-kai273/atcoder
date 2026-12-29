INF = float("inf")

n = int(input())
abc_list = list()

for _ in range(n):
    abc_list.append(tuple(map(int, input().split())))

dp = [[INF] * 2 for _ in range(n)]
dp[0][0] = 0
dp[0][1] = abc_list[0][2]

for i in range(1, n):
    a, b, c = abc_list[i]
    pa, pb, _ = abc_list[i - 1]
    dp[i][0] = min(
        abs(a - pa) + abs(b - pb) + dp[i - 1][0],
        abs(a - pb) + abs(b - pa) + dp[i - 1][1],
    )
    dp[i][1] = min(
        abs(b - pa) + abs(a - pb) + c + dp[i - 1][0],
        abs(b - pb) + abs(a - pa) + c + dp[i - 1][1],
    )

print(min(dp[n - 1][0], dp[n - 1][1]))
