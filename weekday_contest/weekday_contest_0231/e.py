n, k = map(int, input().split())
s = input()


def count(limit: int) -> int:
    dp = [0] * n
    stack = list()
    answer = 0

    for i, c in enumerate(s):
        if c == "(":
            stack.append((i, 0))
        elif stack:
            j, child_depth = stack.pop()
            depth = child_depth + 1
            if stack:
                p, prev_depth = stack[-1]
                stack[-1] = (p, max(prev_depth, depth))
            if depth <= limit:
                dp[i] = 1
                if j > 0:
                    dp[i] += dp[j - 1]
                answer += dp[i]
    return answer


print(count(k) - count(k - 1))
