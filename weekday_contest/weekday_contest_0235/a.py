n, l = map(int, input().split())
count = 0

for _ in range(n):
    a, b = map(int, input().split())
    if b == 0 and a >= l:
        count += 1

print(count)
