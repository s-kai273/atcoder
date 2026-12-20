n = int(input())
a_list = list(map(int, input().split()))
index_dict = dict()

for i, a in enumerate(a_list):
    index_dict.setdefault(a, []).append(i)

min_len = float("inf")

for key in index_dict.keys():
    if len(index_dict[key]) < 2:
        continue
    indexes = index_dict[key]
    for i in range(1, len(indexes)):
        min_len = min(min_len, indexes[i] - indexes[i - 1] + 1)

if min_len == float("inf"):
    min_len = -1
print(min_len)
