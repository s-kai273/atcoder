n, k = map(int, input().split())
s = input()

next_hash = [n] * (n + 1)

for i in range(n - 1, -1, -1):
    if s[i] == "#":
        next_hash[i] = i
    else:
        next_hash[i] = next_hash[i + 1]

first = next_hash[0]
last = s.rfind("#")
answer = 0

for i in range(n - 2 * k + 1):
    if i > first:
        break

    left = next_hash[i + k]

    if left == n:
        lower = i + k
        upper = n - k
    else:
        lower = max(i + k, last - k + 1)
        upper = min(n - k, left)

    answer += max(0, upper - lower + 1)

print(answer)
