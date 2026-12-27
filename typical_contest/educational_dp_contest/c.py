n = int(input())
hp_list = [(0, 0, 0)] + list()

for _ in range(n):
    a, b, c = map(int, input().split())
    hp_list.append((a, b, c))

INF = float("inf")
dp = [[-INF] * 3 for _ in range(n + 1)]
dp[0] = [0, 0, 0]

for i in range(1, n + 1):
    for hp_type in range(3):
        for j in range(3):
            if hp_type == j:
                continue
            dp[i][hp_type] = max(dp[i][hp_type], hp_list[i][hp_type] + dp[i - 1][j])

print(max(dp[n]))
