n = int(input())
ab_list = list()

for _ in range(n):
    a, b = map(int, input().split())
    ab_list.append((a, b))

si, ei = 0, 1
answer = n
cur_interval = [ab_list[0][0], ab_list[0][1]]

while ei < n:
    a, b = ab_list[ei]
    within_range = cur_interval[0] <= b and a <= cur_interval[1]
    if within_range:
        cur_interval[0] = max(cur_interval[0], ab_list[ei][0])
        cur_interval[1] = min(cur_interval[1], ab_list[ei][1])
        ei += 1
    if not within_range or ei == n:
        c = ei - si
        answer += (c - 1) * c // 2
        si += 1
        if si < n:
            cur_interval = [ab_list[si][0], ab_list[si][1]]

print(answer)
