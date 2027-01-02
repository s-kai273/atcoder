n = int(input())
a_list = list(map(int, input().split()))

c1 = a_list.count(1)
c2 = a_list.count(2)
c3 = a_list.count(3)

pdp = [[0.0] * (n + 1) for _ in range(n + 1)]

for k in range(c3 + 1):
    cdp = [[0.0] * (n + 1) for _ in range(n + 1)]
    for j in range(c2 + (c3 - k) + 1):
        for i in range(c1 + (c2 - j) + (c3 - k) + 1):
            if i == j == k == 0:
                continue

            val = n
            if i > 0:
                val += i * cdp[i - 1][j]
            if j > 0:
                val += j * cdp[i + 1][j - 1]
            if k > 0:
                val += k * pdp[i][j + 1]

            cdp[i][j] = val / (i + j + k)

    pdp = cdp

print(pdp[c1][c2])
