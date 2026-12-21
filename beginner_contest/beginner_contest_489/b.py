n, m = map(int, input().split())
match_set = set()

for _ in range(m):
    a, b = map(int, input().split())
    gv, sv = max(a, b), min(a, b)
    match_set.add((gv, sv))

print(len(match_set))
