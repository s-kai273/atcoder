from math import factorial

n, m = map(int, input().split())
s_dict = {
    int("0" * m, 2): 0,
    int("1" * m, 2): 0,
}

for _ in range(n):
    s = int(input(), 2)
    s_dict[s] = s_dict.get(s, 0) + 1

s_keys = sorted(s_dict.keys())

for i in range(1, len(s_keys)):
    if s_keys[i] & s_keys[i - 1] != s_keys[i - 1]:
        print(0)
        break
else:
    answer = 1
    for s in s_keys:
        answer *= factorial(s_dict[s])

    for i in range(1, len(s_keys)):
        count_diff = format(s_keys[i], "b").count("1") - format(
            s_keys[i - 1], "b"
        ).count("1")
        answer *= factorial(count_diff)
    print(answer % 998244353)
