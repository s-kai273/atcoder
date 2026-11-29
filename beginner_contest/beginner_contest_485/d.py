n = int(input())
s = input()

si = max(s.find(ch) for ch in "ABC") + 1
ei = min(s.rfind(ch) for ch in "ABC")

count = 0
cnt_dict = {"A": 0, "B": 0, "C": 0}
j = si

for i in range(si, ei):
    while j <= ei and min(cnt_dict.values()) == 0:
        cnt_dict[s[j]] += 1
        j += 1

    if min(cnt_dict.values()) == 0:
        continue

    count += ei - j + 1
    cnt_dict[s[i]] -= 1

print(count)
