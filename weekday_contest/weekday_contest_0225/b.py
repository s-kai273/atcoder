n, q = map(int, input().split())
c_list = list(map(int, input().split()))
a_list = list(map(int, input().split()))

for _ in range(q):
    s, t = map(int, input().split())
    move_w = a_list[s - 1]
    available_w = c_list[t - 1] - a_list[t - 1]

    if available_w > move_w:
        a_list[t - 1] += move_w
        a_list[s - 1] -= move_w
    else:
        a_list[t - 1] += available_w
        a_list[s - 1] -= available_w

print(*a_list)
