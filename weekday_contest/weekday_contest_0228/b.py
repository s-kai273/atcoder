n, w = map(int, input().split())
s = input()
t = input()

answer = 0

for time in range(n):
    cur_s = s[time : time + w] if time + w <= n else s[time:] + s[: w - (n - time)]
    for i in range(w):
        if t[i] == "?":
            continue
        if t[i] != cur_s[i]:
            break
    else:
        answer += 1

print(answer)
