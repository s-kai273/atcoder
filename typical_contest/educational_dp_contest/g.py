from collections import deque

n, m = map(int, input().split())
graph = [list() for _ in range(n)]
in_degs = [0] * n

for _ in range(m):
    x, y = map(int, input().split())
    in_degs[y - 1] += 1
    graph[x - 1].append(y - 1)

queue = deque([i for i, inc in enumerate(in_degs) if inc == 0])
order = list()

while queue:
    ci = queue.popleft()
    order.append(ci)
    for ni in graph[ci]:
        in_degs[ni] -= 1
        if in_degs[ni] == 0:
            queue.append(ni)

order.reverse()

dp = [0] * n
for i in order:
    for j in graph[i]:
        dp[i] = max(dp[i], dp[j] + 1)

print(max(dp))
