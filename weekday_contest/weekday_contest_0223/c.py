n, k, x = map(int, input().split())
score_pairs = [tuple(map(int, input().split())) for _ in range(n)]
score_pairs.sort(key=lambda x: x[1] - x[0])

rest = k
last_i = -1
for i, (a, b) in enumerate(score_pairs):
    if a >= b:
        pass
    elif rest >= (b - a - 1) // x + 1:
        rest -= (b - a - 1) // x + 1
    else:
        break
    last_i = i

print(n - (last_i + 1))
