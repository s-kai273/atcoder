n = int(input())
s = input()


def switch(ch: str) -> str:
    if ch == "R":
        return "G"
    elif ch == "G":
        return "B"
    else:
        return "R"


count_dict = {-1: 0, 0: 0, 1: 0}
answer = 0

for i in range(n):
    left, right = 0, 0
    if i > 0:
        left = (s[i - 1] == switch(s[i])) - (s[i - 1] == s[i])
    if i < n - 1:
        right = (switch(s[i]) == s[i + 1]) - (s[i] == s[i + 1])

    count_dict[left] += 1
    answer += count_dict[-right]

print(answer)
