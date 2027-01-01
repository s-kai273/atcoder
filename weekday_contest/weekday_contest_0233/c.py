n = int(input())
sf_list = list()

for _ in range(n):
    s, f = map(int, input().split())
    sf_list.append((s, f))

sf_list.sort()

count = 0
cur_max = sf_list[0]

for s, f in sf_list:
    if s > cur_max[0] and f < cur_max[1]:
        count += 1
    if f > cur_max[1]:
        cur_max = (s, f)

print(count)
