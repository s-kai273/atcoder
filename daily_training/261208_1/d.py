s = input()
t = input()
answer = list()

ci = 0
for i, ch in enumerate(t):
    if s[ci] == ch:
        answer.append(i + 1)
        ci += 1
    if ci == len(s):
        break

print(*answer)
