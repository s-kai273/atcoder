from collections import deque

n, m = map(int, input().split())
graph = [list() for _ in range(n)]
in_list = [0] * n

for _ in range(m):
    x, y = map(int, input().split())
    in_list[y - 1] += 1
    graph[x - 1].append(y - 1)

queue = deque([i for i, inc in enumerate(in_list) if inc == 0])
vi_list = list()

while queue:
    ci = queue.popleft()
    vi_list.append(ci)
    for ni in graph[ci]:
        in_list[ni] -= 1
        if in_list[ni] == 0:
            queue.append(ni)

vi_list.reverse()

dp = [0] * n
answer = 0
for i in vi_list:
    for j in graph[i]:
        dp[i] = max(dp[i], dp[j] + 1)
    answer = max(answer, dp[i])

print(answer)
