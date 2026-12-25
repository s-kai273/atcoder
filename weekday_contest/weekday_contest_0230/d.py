n, l, r = map(int, input().split())
a_list = list(map(int, input().split()))

answer = float("inf")
for mask in range(1 << n):
    prev_val = None
    prev_side = None
    count = 0
    li, ri = 0, n - 1
    for i in range(n):
        ci = None
        lselected = None
        side = (mask >> i) & 1
        if side:
            ci = li
            li += 1
        else:
            ci = ri
            ri -= 1
        if prev_side is not None and side != prev_side:
            count += 1
        if prev_val is not None and not (l <= abs(a_list[ci] - prev_val) <= r):
            break
        prev_val = a_list[ci]
        prev_side = side
    else:
        answer = min(answer, count)

if answer is float("inf"):
    answer = -1
print(answer)
