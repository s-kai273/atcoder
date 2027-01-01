import bisect

n, k, h = map(int, input().split())
lr_list = [tuple(map(int, input().split())) for _ in range(n)]

psd_dict = dict()

for l, r in lr_list:
    psd_dict[l] = psd_dict.get(l, 0) + 1
    psd_dict[r] = psd_dict.get(r, 0) - 1

ps_keys = sorted(psd_dict.keys())
ps_dict = {0: 0, h: 0}
cur = 0

for t in ps_keys:
    cur += psd_dict[t]
    ps_dict[t] = cur

ps_keys = sorted(ps_dict.keys())
ps_values = list(
    map(lambda item: item[1], sorted(ps_dict.items(), key=lambda item: item[0]))
)
print(ps_dict)
print(ps_keys)
print(ps_values)
for i in range(n):
    r = lr_list[i][1]
    count = ps_dict[r]
    ikey = bisect.bisect_left(ps_keys, r)
    lti = bisect.bisect_left(ps_values[ikey:], 0)
    print(f"i: {i}, lti: {lti}, ps_values: {ps_values[ikey + lti]}, {ps_values[ikey:]}")
    if ps_values[ikey + lti] != 0:
        print(0)
    else:
        rti = bisect.bisect_right(ps_values[ikey:], 0) - 1
        print(ps_keys[ikey + rti] - ps_keys[ikey])
