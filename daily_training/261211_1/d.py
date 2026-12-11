from collections import deque

q = int(input())
queue = deque()

for _ in range(q):
    q_parts = list(map(int, input().split()))
    if q_parts[0] == 1:
        queue.append(q_parts[1])
    else:
        print(queue.popleft())
