n, s, k, t = map(int, input().split())
x_list = list(map(int, input().split()))

max_ld = s - x_list[0] if s > x_list[0] else 0
max_rd = x_list[-1] - s if s < x_list[-1] else 0

answer = 2 * max_ld + max_rd if max_ld < max_rd else max_ld + 2 * max_rd
answer += ((n - 1) // k) * t

print(answer)
