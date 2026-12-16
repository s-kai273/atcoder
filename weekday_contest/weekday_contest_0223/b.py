n, l, u = map(int, input().split())
t_list = list(map(int, input().split()))

stopped = True
count = 0

for t in t_list:
    if t <= l and stopped:
        stopped = False
        count += 1
    elif t >= u:
        stopped = True

print(count)
