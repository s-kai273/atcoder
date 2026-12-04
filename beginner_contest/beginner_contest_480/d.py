import bisect
from itertools import accumulate

n, q = map(int, input().split())
a_list = list(map(int, input().split()))

a_sum_list = list(accumulate(a_list, initial=0))
block_sum_list = list(accumulate(a_sum_list[1:], initial=0))
x_list = [0] + list(accumulate(range(1, n), initial=1))

print(a_sum_list)
print(block_sum_list)
print(x_list)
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
