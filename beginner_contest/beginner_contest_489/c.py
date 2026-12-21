import bisect

n, q = map(int, input().split())
prefix_delta_dict = {-1: 0}
prefix_start_delta_dict = dict()
prefix_end_delta_dict = dict()

for _ in range(n):
    l, r = map(int, input().split())
    prefix_start_delta_dict[l] = prefix_start_delta_dict.get(l, 0) + 1
    prefix_end_delta_dict[r] = prefix_end_delta_dict.get(r, 0) + 1
    prefix_delta_dict[l] = prefix_delta_dict.get(l, 0) - 1
    prefix_delta_dict[r] = prefix_delta_dict.get(r, 0) + 1

cur_sum = n
prefix_dict = {-1: n}
times = sorted(prefix_delta_dict.keys())
for t in times:
    cur_sum += prefix_delta_dict[t]
    prefix_dict[t] = cur_sum

cur_start_sum = 0
prefix_start_dict = {-1: 0}
for t in times:
    cur_start_sum += prefix_start_delta_dict[t] if t in prefix_start_delta_dict else 0
    prefix_start_dict[t] = cur_start_sum

cur_end_sum = 0
prefix_end_dict = {-1: 0}
for t in times:
    cur_end_sum += prefix_end_delta_dict[t] if t in prefix_end_delta_dict else 0
    prefix_end_dict[t] = cur_end_sum

print(f"prefix_start_dict: {prefix_start_dict}")
print(f"prefix_end_dict: {prefix_end_dict}")
print(f"prefix_delta_dict: {prefix_delta_dict}")
print(f"prefix_dict: {prefix_dict}")
print(f"times: {times}")
for _ in range(q):
    s, e = map(int, input().split())
    si = bisect.bisect_right(times, s) - 1
    ei = bisect.bisect_right(times, e) - 1
    tsi = times[si - 1]
    tei = times[ei]
    print(
        (prefix_end_dict[tei] - prefix_end_dict[tsi])
        - (prefix_start_dict[tei] - prefix_start_dict[tsi])
    )
