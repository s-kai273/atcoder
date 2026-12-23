import sys

sys.setrecursionlimit(10**6)

MOD = 998244353

n = int(input())
a = list(map(int, input().split()))

graph = [[] for _ in range(n)]

for _ in range(n - 1):
    u, v = map(int, input().split())
    u -= 1
    v -= 1
    graph[u].append(v)
    graph[v].append(u)


def dfs(v, parent):
    dp = [0, 0, 0]
    dp[a[v]] = 1

    for u in graph[v]:
        if u == parent:
            continue

        child = dfs(u, v)
        ndp = [0, 0, 0]

        for i in range(3):
            for j in range(3):
                patterns = dp[i] * child[j]
                if j == 2:
                    ndp[i] += patterns
                if i + j <= 2:
                    ndp[i + j] += patterns

        dp = [x % MOD for x in ndp]

    return dp


print(dfs(0, -1)[2])
