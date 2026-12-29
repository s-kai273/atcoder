l = input()
s = input()

count = 0

for i in range(1, len(s)):
    if (s[i] not in l and s[i - 1] in l) or (s[i] in l and s[i - 1] not in l):
        count += 1

print(count)
