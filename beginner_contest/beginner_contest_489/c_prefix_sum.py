import bisect

n, q = map(int, input().split())
sp_diff_dict = {0: 0}
ep_diff_dict = {0: 0}

for _ in range(n):
    l, r = map(int, input().split())
    sp_diff_dict[l] = sp_diff_dict.get(l, 0) + 1
    ep_diff_dict[r] = ep_diff_dict.get(r, 0) + 1

sp_prefix_keys = sorted(sp_diff_dict.keys())
ep_prefix_keys = sorted(ep_diff_dict.keys())

sp_prefix_dict = dict()
ep_prefix_dict = dict()

cur_sum = 0
for key in sp_prefix_keys:
    cur_sum += sp_diff_dict[key]
    sp_prefix_dict[key] = cur_sum

cur_sum = 0
for key in ep_prefix_keys:
    cur_sum += ep_diff_dict[key]
    ep_prefix_dict[key] = cur_sum

for _ in range(q):
    s, e = map(int, input().split())
    si = bisect.bisect_left(sp_prefix_keys, e) - 1
    ei = bisect.bisect_right(ep_prefix_keys, s) - 1
    sp_key = sp_prefix_keys[si]
    ep_key = ep_prefix_keys[ei]
    print(n - sp_prefix_dict[sp_key] + ep_prefix_dict[ep_key])
