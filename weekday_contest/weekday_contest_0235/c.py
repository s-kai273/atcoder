n, k, x = map(int, input().split())
rs_list = [tuple(map(int, input().split())) for _ in range(n)]

rs_list.sort(key=lambda rs: -rs[1])

count = 0
answer = 0

for r, s in rs_list:
    if r > x:
        continue
    answer += s
    count += 1
    if count == k:
        break

print(answer)
