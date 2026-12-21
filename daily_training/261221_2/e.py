n = int(input())
p_list = list(map(int, input().split()))
q_list = [-1] * n

for i, p in enumerate(p_list):
    q_list[p - 1] = i + 1

print(*q_list)
