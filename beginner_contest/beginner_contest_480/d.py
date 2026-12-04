import bisect

n, q = map(int, input().split())
a_list = list(map(int, input().split()))

a_sum_list = [0]
block_sum_list = [0]
cur_sum = 0
for i in range(n):
    cur_sum += a_list[i]
    a_sum_list.append(cur_sum)
    block_sum_list.append(block_sum_list[-1] + cur_sum)

x_list = [0, 1]
d = 1
for _ in range(n - 1):
    x_list.append(x_list[-1] + d)
    d += 1

for _ in range(q):
    l, r = map(int, input().split())
    lxi = bisect.bisect_right(x_list, l) - 1
    lx = x_list[lxi]
    lyi = l - lx + 1

    rxi = bisect.bisect_right(x_list, r) - 1
    rx = x_list[rxi]
    ryi = r - rx + 1

    print(
        (block_sum_list[rxi - 1] + a_sum_list[ryi])
        - (block_sum_list[lxi - 1] + a_sum_list[lyi - 1])
    )
