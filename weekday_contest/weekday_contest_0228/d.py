n, m = map(int, input().split())
graph = [dict() for _ in range(n)]
pc_list = [0] * n

for i in range(m):
    u, v = map(int, input().split())
    graph[u - 1].setdefault(v - 1, 0)
    graph[u - 1][v - 1] += 1
    graph[v - 1].setdefault(u - 1, 0)
    graph[v - 1][u - 1] += 1
    pc_list[u - 1] += 1
    pc_list[v - 1] += 1

start_points = list(range(n))
start_points.sort(key=lambda sp: pc_list[sp])

answer = 0
count = 0
cur = 0

for sp in start_points:
    if len(graph[sp].keys()) > 0:
        cur = sp
        break

while count < m:
    if len(graph[cur].keys()) == 0:
        answer += 1
        for sp in start_points:
            if len(graph[sp].keys()) > 0:
                cur = sp
                break
        continue
    key = list(graph[cur].keys())[0]
    graph[cur][key] -= 1
    graph[key][cur] -= 1
    if graph[cur][key] == 0:
        del graph[cur][key]
    if graph[key][cur] == 0:
        del graph[key][cur]
    cur = key
    count += 1

print(answer)
