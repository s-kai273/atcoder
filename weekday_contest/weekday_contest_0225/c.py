n, q = map(int, input().split())
a_list = [list(map(int, input().split())) for _ in range(n)]

rot = 0

for _ in range(q):
    query = list(map(int, input().split()))
    if query[0] == 1:
        rot = (rot + 1) % 4
    else:
        r, c = query[1] - 1, query[2] - 1
        for _ in range(rot):
            r, c = n - 1 - c, r
        print(a_list[r][c])
