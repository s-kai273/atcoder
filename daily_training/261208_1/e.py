from itertools import permutations

n, k = map(int, input().split())
s = input()

count = 0
verified = set()

for cur_s in permutations(s, n):
    if cur_s in verified:
        continue
    verified.add(cur_s)
    for i in range(n - k + 1):
        palindrome = True
        for j in range(k // 2):
            if cur_s[i + j] != cur_s[i + k - 1 - j]:
                palindrome = False
                break
        if palindrome:
            break
    else:
        count += 1

print(count)
