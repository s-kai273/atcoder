import bisect

n = int(input())
a_list = sorted(map(int, input().split()))
q = int(input())

ps_list = [0]
cur_sum = 0

for a in a_list:
    cur_sum += a
    ps_list.append(cur_sum)

a_sum = sum(a_list)
x_sum = 0
for _ in range(q):
    x = int(input())
    x_sum += x
    i = bisect.bisect_right(a_list, -x_sum) - 1
    print(a_sum - ps_list[i + 1] + x_sum * (n - i - 1))
