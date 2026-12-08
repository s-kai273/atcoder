from more_itertools import distinct_permutations

n, k = map(int, input().split())
s = input()

count = 0

for cur_s in distinct_permutations(s, n):
    for i in range(n - k + 1):
        ts = cur_s[i : i + k]
        if ts == ts[::-1]:
            break
    else:
        count += 1

print(count)
