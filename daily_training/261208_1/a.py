n, k = map(int, input().split())
a_list = list(map(int, input().split()))
answer = list()

for a in a_list:
    if a % k == 0:
        answer.append(a // k)

print(*answer)
