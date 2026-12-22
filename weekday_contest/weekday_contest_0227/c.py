n, m, x = map(int, input().split())
a_list = list(map(int, input().split()))
b_list = list(map(int, input().split()))

min_wd = 0
cur_wd = 0

for b in b_list:
    cur_wd += b
    min_wd = min(min_wd, cur_wd)

answer = 0

for a in a_list:
    if a + min_wd < x:
        answer += 1

print(answer)
