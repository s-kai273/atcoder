n, x = map(int, input().split())
answer = 0

for _ in range(n):
    a, b = map(int, input().split())
    if a == x or b == x:
        answer += 1

print(answer)
