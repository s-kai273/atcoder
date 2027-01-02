from itertools import permutations

s = input()
b = int(input())

s_count = dict()

for ch in s:
    s_count[ch] = s_count.get(ch, 0) + 1

answer = list()

for cur_s in set(permutations(s)):
    cur_s = "".join(cur_s)
    cur_s_num = int(cur_s)
    if cur_s[0] == "0":
        continue

    max_i = 0
    for i in range(10**20):
        if cur_s_num < b**i:
            max_i = i
            break

    cs_list = list()
    cur = int(cur_s)
    for i in range(max_i - 1, -1, -1):
        base = b**i
        cs_list.append(str(cur // base))
        cur = cur % base

    cur_count = dict()
    for ch in cs_list:
        cur_count[ch] = cur_count.get(ch, 0) + 1

    if cur_count == s_count:
        answer.append(int(cur_s))

answer.sort()
for val in answer:
    print(val)
