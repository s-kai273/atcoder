l = int(input())
s = input()

answer = 0

if len(s) >= l:
    answer += 1

for ch in s:
    if ord("A") <= ord(ch) <= ord("Z"):
        answer += 1
        break

for ch in s:
    if ord("a") <= ord(ch) <= ord("z"):
        answer += 1
        break

for ch in s:
    if ord("0") <= ord(ch) <= ord("9"):
        answer += 1
        break

print(answer)
