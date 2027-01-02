n = int(input())
a_list = list(map(int, input().split()))

a_dict = dict()

for a in a_list:
    a_dict[a] = a_dict.get(a, 0) + 1

max_key = -1
for key, _ in filter(lambda a: a[1] == 1, a_dict.items()):
    max_key = max(max_key, key)

if max_key == -1:
    print(-1)
else:
    print(a_list.index(max_key) + 1)
