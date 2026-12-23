import bisect

n, q = map(int, input().split())
sp_list = list()
ep_list = list()

for _ in range(n):
    l, r = map(int, input().split())
    sp_list.append(l)
    ep_list.append(r)

sp_list.sort()
ep_list.sort()

for _ in range(q):
    s, e = map(int, input().split())
    sc = bisect.bisect_left(sp_list, e) - 1
    ec = bisect.bisect_right(ep_list, s) - 1
    print(n - sc + ec)
