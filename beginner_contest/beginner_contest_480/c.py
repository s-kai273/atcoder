n, k, t = map(int, input().split())
a_list = sorted(map(int, input().split()))

ct = 0
cnt = 0

for i, a in enumerate(a_list):
    tt = min(a, t)
    if i == 0:
        cnt += (tt - ct - 1) // k + 1
    elif tt - ct >= k:
        cnt += (tt - ct - 1) // k
    ct = tt

    if ct == t:
        break

else:
    cnt += (t - ct - 1) // k

print(cnt)
