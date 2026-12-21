n = int(input())
a_set = set(map(int, input().split()))

answer = -1
for i in range(2001):
    if i not in a_set:
        answer = i
        break

print(answer)
