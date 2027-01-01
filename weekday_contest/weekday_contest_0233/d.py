INF = float("inf")
n = int(input())
dp = [[-INF] * 2 for _ in range(n + 1)]

tdict = {"A": 0, "B": 1}

dp[0][tdict["B"]] = 0

for i in range(1, n + 1):
    cur = list(input().split())
    t = cur[0]
    r = int(cur[1])
    c = int(cur[2])

    if t == "A":
        dp[i][tdict["A"]] = max(dp[i - 1][tdict["B"]] + r, dp[i - 1][tdict["A"]])
        dp[i][tdict["B"]] = max(dp[i - 1][tdict["A"]] - c, dp[i - 1][tdict["B"]])
    else:
        dp[i][tdict["A"]] = max(dp[i - 1][tdict["B"]] - c, dp[i - 1][tdict["A"]])
        dp[i][tdict["B"]] = max(dp[i - 1][tdict["A"]] + r, dp[i - 1][tdict["B"]])

print(max(dp[n]))
