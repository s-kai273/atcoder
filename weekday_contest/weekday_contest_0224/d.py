n, k = map(int, input().split())

prefix_dict = dict()

for _ in range(n):
    s, t = map(int, input().split())
    prefix_dict[s] = prefix_dict.get(s, 0) + 1
    prefix_dict[t] = prefix_dict.get(t, 0) - 1

count = 0
max_span = 0
start_t = -1
for i, cur_t in enumerate(sorted(prefix_dict.keys())):
    if count == k and count + prefix_dict[cur_t] != k:
        max_span = max(max_span, cur_t - start_t)
    elif count != k and count + prefix_dict[cur_t] == k:
        start_t = cur_t
    elif i == len(prefix_dict.keys()) - 1 and count + prefix_dict[cur_t] == k:
        max_span = max(max_span, cur_t - start_t)
    count += prefix_dict[cur_t]

print(max_span)
