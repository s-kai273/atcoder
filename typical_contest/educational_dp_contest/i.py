n = int(input())
p_list = list(map(float, input().split()))

pn = 1
pa = 0
pb = 0
for p in p_list:
    pn *= p
    pa += (1 - p) / p
    pb += ((1 - p) / p) ** 2

dp = [1.0] * (n + 1)
dp[n] = pn
dp[n - 1] = pn * pa

for i in range(n - 2, 0, -1):
    dp[i] = dp[i + 1] * pa - dp[i + 2] * pb

print(sum(dp[n // 2 + 1 :]))
