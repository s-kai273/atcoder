n = int(input())
a_list = list(map(int, input().split()))
b_list = list(map(int, input().split()))

answer = 0

for i in range(n):
    cur_b_list = b_list[i:] + b_list[:i]
    count = 0
    for j in range(n):
        if a_list[j] == cur_b_list[j]:
            count += 1

    answer = max(answer, count)

print(answer)
