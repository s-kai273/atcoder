INF = 10**3
n = int(input())
a_list = list(map(int, input().split()))

c1 = a_list.count(1)
c2 = a_list.count(2)
c3 = a_list.count(3)

memo = [[[None] * (n + 1) for _ in range(n + 1)] for _ in range(n + 1)]
memo[0][0][0] = 0.0


def dp(i: int, j: int, k: int) -> float:
    if memo[i][j][k] is not None:
        return memo[i][j][k]
    val = n
    if i > 0:
        val += (
            i * memo[i - 1][j][k]
            if memo[i - 1][j][k] is not None
            else i * dp(i - 1, j, k)
        )
    if j > 0:
        val += (
            j * memo[i + 1][j - 1][k]
            if memo[i + 1][j - 1][k] is not None
            else j * dp(i + 1, j - 1, k)
        )
    if k > 0:
        val += (
            k * memo[i][j + 1][k - 1]
            if memo[i][j + 1][k - 1] is not None
            else k * dp(i, j + 1, k - 1)
        )

    memo[i][j][k] = val / (i + j + k)
    return memo[i][j][k]


print(dp(c1, c2, c3))
