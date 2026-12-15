MOD = 998244353

n = int(input())
s = input()

dp = [[[0] * 10 for _ in range(1 << 10)] for _ in range(n + 1)]

for i, ch in enumerate(s):
    ch_code = ord(ch) - ord("A")
    bit = 1 << ch_code

    for mask in range(1 << 10):
        for last in range(10):
            count = dp[i][mask][last]

            if count == 0:
                continue

            dp[i + 1][mask][last] += count

            if last == ch_code or not (mask & bit):
                cur_mask = mask | bit
                dp[i + 1][cur_mask][ch_code] += count
                dp[i + 1][cur_mask][ch_code] %= MOD

    dp[i + 1][bit][ch_code] += 1
    dp[i + 1][bit][ch_code] %= MOD

answer = sum(map(sum, dp[n])) % MOD
print(answer)
