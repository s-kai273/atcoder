from collections import deque

n = int(input())
a_list = list(map(int, input().split()))

graph = [list() for _ in range(n)]

for _ in range(n - 1):
    u, v = map(int, input().split())
    graph[u - 1].append(v - 1)
    graph[v - 1].append(u - 1)

start_p_list = list()
visited = set()
queue = deque([0])

while queue:
    cur = queue.popleft()
    visited.add(cur)
    if len(graph[cur]) == 1:
        start_p_list.append(cur)
    for p in graph[cur]:
        if p not in visited:
            queue.append(p)

answer = 1
cur_count = 0
visited = set()

for sp in start_p_list:
    if sp in visited:
        continue
    cur = sp
    while cur_count <= 2:
        if a_list[cur] == 1 and cur_count == 2:
            cur_count = 0
            break
        visited.add(cur)
        if a_list[cur] == 1:
            cur_count += 1
        elif cur_count == 2:
            answer *= 2
        i = 0
        while graph[cur][i] in visited:
            i += 1
            if i == len(graph[cur]):
                if cur_count < 2:
                    answer = 0
                i = -1
                break
        if i == -1:
            break
        cur = graph[cur][i]

print(answer)
