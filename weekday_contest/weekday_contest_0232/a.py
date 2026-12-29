n, l, d, b = map(int, input().split())
p_list = list(map(int, input().split()))

count = 0

for p in p_list:
    if l <= p and b >= p - d:
        count += 1

print(count)
