n = int(input())
s = input()
answer = 0

for ch in s:
    if ch == "o":
        answer += 1
    else:
        answer -= 1

print(answer)
