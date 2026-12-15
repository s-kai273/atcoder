MOD = 998244353

n = int(input())
s = input()

dp = [[0] * 10 for _ in range(1 << 10)]

for i, ch in enumerate(s):
    ch_code = ord(ch) - ord("A")
    bit = 1 << ch_code
    ndp = [row[:] for row in dp]

    for mask in range(1 << 10):
        for last in range(10):
            count = dp[mask][last]

            if count == 0:
                continue

            if last == ch_code or not (mask & bit):
                cur_mask = mask | bit
                ndp[cur_mask][ch_code] += count
                ndp[cur_mask][ch_code] %= MOD

    ndp[bit][ch_code] += 1
    ndp[bit][ch_code] %= MOD
    dp = ndp

answer = sum(map(sum, dp)) % MOD
print(answer)
