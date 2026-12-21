from collections import deque

n, k = map(int, input().split())
a_list = list(map(int, input().split()))

color_set = set()
used_colors = deque()
answer = 0

for a in a_list:
    if a not in color_set:
        color_set.add(a)
        used_colors.append(a)
        if len(used_colors) > k:
            old_color = used_colors.popleft()
            color_set.remove(old_color)
            answer += 1
    else:
        used_colors.remove(a)
        used_colors.append(a)

print(answer)
