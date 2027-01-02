from itertools import permutations
from collections import Counter

s = input()
b = int(input())

s_count = Counter(s)
answer = list()

for cur_s in set(permutations(s)):
    if cur_s[0] == "0":
        continue

    cur_s_num = int("".join(cur_s))
    d_list = list()

    cur = cur_s_num
    while cur > 0:
        cur, r = divmod(cur, b)
        d_list.append(str(r))

    if s_count == Counter(d_list):
        answer.append(cur_s_num)

for val in sorted(answer):
    print(val)
