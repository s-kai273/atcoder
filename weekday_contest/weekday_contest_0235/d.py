import bisect

n, k, h = map(int, input().split())
lr_list = [tuple(map(int, input().split())) for _ in range(n)]

diff_dict = dict()

for l, r in lr_list:
    diff_dict[l] = diff_dict.get(l, 0) + 1
    diff_dict[r] = diff_dict.get(r, 0) - 1

ps_keys = sorted(diff_dict.keys())
full_list = list()
cur = 0

for t in ps_keys:
    cur += diff_dict[t]
    if cur == k:
        full_list.append(t)
full_list.append(h)

for i in range(n):
    r = lr_list[i][1]
    fi = bisect.bisect_left(full_list, r)
    print(full_list[fi] - r)
