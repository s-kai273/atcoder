import bisect

t = int(input())


def solve(n: int, s_list: list[int]):
    count = 2
    fs, es = s_list[0], s_list[-1]
    s_parts = sorted(s_list[1:-1])

    cur_s = fs

    prev_ti = -1
    while 2 * cur_s < es:
        target_s = 2 * cur_s
        ti = bisect.bisect_right(s_parts, target_s) - 1
        if prev_ti == ti:
            count = -1
            break
        cur_s = s_parts[ti]
        count += 1
        prev_ti = ti

    print(count)


for _ in range(t):
    n = int(input())
    s_list = list(map(int, input().split()))
    solve(n, s_list)
