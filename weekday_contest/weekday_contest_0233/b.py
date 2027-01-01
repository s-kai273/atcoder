n, m = map(int, input().split())
a_list = list(map(int, input().split()))

seat_list = set(range(1, n + 1))
count = 0

for a in a_list:
    if a in seat_list:
        seat_list.remove(a)
    elif a < n and a + 1 in seat_list:
        seat_list.remove(a + 1)
    else:
        continue
    count += 1

print(count)
