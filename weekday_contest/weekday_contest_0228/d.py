n, m = map(int, input().split())
graph = [list() for _ in range(n)]
degree = [0] * n

for i in range(m):
    u, v = map(int, input().split())
    graph[u - 1].append(v - 1)
    graph[v - 1].append(u - 1)
    degree[u - 1] += 1
    degree[v - 1] += 1

visited = set()
answer = 0


def dfs(u: int) -> int:
    visited.add(u)
    odd_degree_sum = 0

    if degree[u] % 2 == 1:
        odd_degree_sum += 1

    for v in graph[u]:
        if v not in visited:
            odd_degree_sum += dfs(v)

    return odd_degree_sum


for i in range(n):
    if i in visited or degree[i] == 0:
        continue
    answer += max(1, (dfs(i) - 1) // 2 + 1)

print(answer)
