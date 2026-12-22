n, t = input().split()
n = int(n)

answer = 0

for _ in range(n):
    s = input()
    if s.endswith("." + t):
        answer += 1

print(answer)
