import sys

n, l, r = map(int, input().split())
a_list = list(map(int, input().split()))

if n == 1:
    print(0)
    sys.exit(0)

INF = float("inf")
LEFT = 1
RIGHT = 0

dp = [[[INF, INF] for _ in range(n)] for _ in range(n)]

dp[1][n - 1][LEFT] = 0
dp[0][n - 2][RIGHT] = 0

for length in range(n - 1, 1, -1):
    for li in range(n - length + 1):
        ri = li + length - 1
        for s in range(2):
            if dp[li][ri][s] == INF:
                continue
            prev = a_list[li - 1] if s == LEFT else a_list[ri + 1]
            if l <= abs(prev - a_list[li]) <= r:
                dp[li + 1][ri][LEFT] = min(
                    dp[li + 1][ri][LEFT], dp[li][ri][s] + (s != LEFT)
                )
            if l <= abs(prev - a_list[ri]) <= r:
                dp[li][ri - 1][RIGHT] = min(
                    dp[li][ri - 1][RIGHT], dp[li][ri][s] + (s != RIGHT)
                )

answer = INF

for i in range(n):
    for s in range(2):
        if dp[i][i][s] == INF:
            continue
        prev = a_list[i - 1] if s == LEFT else a_list[i + 1]
        if l <= abs(prev - a_list[i]) <= r:
            answer = min(answer, dp[i][i][s])

print(answer if answer != INF else -1)
