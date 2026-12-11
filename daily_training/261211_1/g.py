from collections import deque

n = int(input())
s = input()
queue = deque([n])

for i in range(n - 1, -1, -1):
    ch = s[i]
    if ch == "L":
        queue.append(i)
    else:
        queue.appendleft(i)

print(*queue)
