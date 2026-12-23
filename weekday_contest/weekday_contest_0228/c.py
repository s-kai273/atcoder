n, m, k = map(int, input().split())
x_list = sorted(map(int, input().split()))

answer = sum(x_list[:k]) + x_list[0] * (m - k)

print(answer)
