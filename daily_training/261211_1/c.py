n, l, r = map(int, input().split())
a_list = list(map(int, input().split()))
answer = list()

for a in a_list:
    if a < l:
        answer.append(l)
    elif a > r:
        answer.append(r)
    else:
        answer.append(a)

print(*answer)
