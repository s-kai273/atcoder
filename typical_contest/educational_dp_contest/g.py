n, m = map(int, input().split())
graph = [[False] * n for _ in range(n)]
inout_list = [[i, 0, 0] for i in range(n)]

for _ in range(m):
    x, y = map(int, input().split())
    inout_list[x - 1][2] += 1
    inout_list[y - 1][1] += 1
    graph[x - 1][y - 1] = True

inout_list.sort(key=lambda inout: (-inout[1], inout[2]))

dp = [0] * n
answer = 0
for i, _, _ in inout_list:
    for j, exist in enumerate(graph[i]):
        if exist:
            dp[i] = max(dp[i], dp[j] + 1)
    answer = max(answer, dp[i])

print(answer)
