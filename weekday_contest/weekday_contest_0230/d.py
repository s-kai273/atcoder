n, l, r = map(int, input().split())
a_list = list(map(int, input().split()))

answer = None
for val in range(1 << n):
    prev_val = None
    prev_lselected = None
    count = 0
    li, ri = 0, n - 1
    for i in range(n):
        ci = None
        lselected = None
        if val & (1 << i) == 1 << i:
            ci = li
            lselected = True
            li += 1
        else:
            ci = ri
            lselected = False
            ri -= 1
        if prev_lselected is not None and lselected != prev_lselected:
            count += 1
        if prev_val is not None and not (l <= abs(a_list[ci] - prev_val) <= r):
            break
        prev_val = a_list[ci]
        prev_lselected = lselected
    else:
        answer = min(answer, count) if answer is not None else count

if answer is None:
    answer = -1
print(answer)
