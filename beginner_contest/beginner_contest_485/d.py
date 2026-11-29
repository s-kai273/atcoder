n = int(input())
s = input()

l_bound = max(s.find(ch) for ch in "ABC") + 1
r_bound = min(s.rfind(ch) for ch in "ABC")

count = 0
cnt_dict = {ch: 0 for ch in "ABC"}
j = l_bound

for i in range(l_bound, r_bound):
    while j <= r_bound and min(cnt_dict.values()) == 0:
        cnt_dict[s[j]] += 1
        j += 1

    if min(cnt_dict.values()) == 0:
        continue

    count += r_bound - j + 1
    cnt_dict[s[i]] -= 1

print(count)
