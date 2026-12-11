n = int(input())
s = input()

ch_count_dict = dict()
l = 0
for r in range(1, n + 1):
    if r != n and s[r] == s[r - 1]:
        continue
    else:
        ch_count_dict[s[l]] = max(ch_count_dict.get(s[l], 0), r - l)
        l = r

answer = sum(ch_count_dict.values())
print(answer)
