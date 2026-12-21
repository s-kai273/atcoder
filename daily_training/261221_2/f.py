n, k, x = map(int, input().split())
a_list = sorted(map(int, input().split()), reverse=True)

answer = n - k
cur_total = 0
for a in a_list[n - k :]:
    cur_total += a
    answer += 1
    if answer > n:
        answer = -1
        break
    if cur_total >= x:
        break
else:
    answer = -1

print(answer)
