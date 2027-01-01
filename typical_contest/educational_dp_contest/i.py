n = int(input())
p_list = [0.0] + list(map(float, input().split()))

dp = [0.0] * (n + 1)
dp[0] = 1.0

for i in range(n):
    ndp = [0.0] * (n + 1)
    for j in range(n):
        if i < j:
            break
        ndp[j] += dp[j] * (1 - p_list[i + 1])
        ndp[j + 1] += dp[j] * p_list[i + 1]
    dp = ndp

print(sum(dp[n // 2 + 1 :]))
