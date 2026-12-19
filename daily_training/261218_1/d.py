n = int(input())
t_list = sorted(map(lambda x: (int(x[1]), x[0] + 1), enumerate(input().split())))
print(t_list)
print(*map(lambda x: x[1], t_list[:3]))
