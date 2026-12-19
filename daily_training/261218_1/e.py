n, m = map(int, input().split())
graph = list()

for _ in range(m):
    u, v = map(int, input().split())
    graph.append((u - 1, v - 1))

min_count = float("inf")
for i in range(2**n + 2):
    count = 0
    for u, v in graph:
        if i >> u & 1 == i >> v & 1:
            count += 1
    min_count = min(min_count, count)

print(min_count)
