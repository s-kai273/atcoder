import sys

sys.setrecursionlimit(10**6)

w = int(input())
s_list = [input() for _ in range(2)]

visited = set()


def dfs(i: int, j: int, selected: bool) -> int:
    visited.add((i, j, selected))
    count = 1 if selected else 0

    for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
        x, y = i + dx, j + dy
        if (
            not (0 <= x <= 1)
            or not (0 <= y <= w - 1)
            or (x, y, not selected) in visited
            or s_list[x][y] == "#"
        ):
            continue
        count += dfs(x, y, not selected)
    return count


answer = 0

for i in range(2):
    for j in range(w):
        count = 0
        if s_list[i][j] == "#":
            continue
        for selected in [True, False]:
            if (i, j, selected) in visited:
                continue
            count = max(count, dfs(i, j, selected))
        answer += count

print(answer)
