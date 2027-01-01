from collections import deque

n = int(input())
ab = [tuple(map(int, input().split())) for _ in range(n)]

max_q = deque()
min_q = deque()

left = 0
answer = 0

for right, (a, b) in enumerate(ab):
    while max_q and ab[max_q[-1]][0] <= a:
        max_q.pop()
    max_q.append(right)

    while min_q and ab[min_q[-1]][1] >= b:
        min_q.pop()
    min_q.append(right)

    while ab[max_q[0]][0] > ab[min_q[0]][1]:
        if max_q[0] == left:
            max_q.popleft()
        if min_q[0] == left:
            min_q.popleft()

        left += 1

    answer += right - left + 1

print(answer)
