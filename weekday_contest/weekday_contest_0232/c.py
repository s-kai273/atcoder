import bisect

n, k = map(int, input().split())
a_list = list(map(int, input().split()))

a_dict = dict()

for i, a in enumerate(a_list):
    a_dict.setdefault(a, list()).append(i)

count = 0

for i, a in enumerate(a_list):
    si = bisect.bisect_right(a_dict[a], i + k)
    count += len(a_dict[a]) - si

print(count)
