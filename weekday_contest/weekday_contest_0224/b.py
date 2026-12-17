n, m, q = map(int, input().split())
hole_dict = {i: set() for i in range(1, n + 1)}

for _ in range(q):
    t, x = map(int, input().split())
    if t == 1:
        new_set = set()
        for j in hole_dict[x]:
            new_set.add(m + 1 - j)
        hole_dict[x] = new_set
    else:
        for key in hole_dict.keys():
            hole_dict[key].add(x)

answer = list()
for hole_set in hole_dict.values():
    answer.append(len(hole_set))

print(*answer)
