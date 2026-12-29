n = int(input())
s = input()

l_dict = {0: [0], 1: list(), -1: list()}
r_dict = {0: [n], 1: list(), -1: list()}


def switch(ch: str) -> str:
    if ch == "R":
        return "G"
    elif ch == "G":
        return "B"
    else:
        return "R"


def score(ch1: str, ch2: str):
    base = 1 if ch1 == ch2 else 0
    score = [base, base]
    if switch(ch1) == ch2:
        score[1] += 1
    else:
        score[1] -= 1
    if ch1 == switch(ch2):
        score[0] += 1
    else:
        score[0] -= 1
    return score


key_pairs = list()
for i in range(1, n):
    l_key, r_key = score(s[i - 1], s[i])
    l_dict[l_key].append(i)
    r_dict[r_key].append(i)
    key_pairs.append((l_key, r_key))

answer = 1
l_count = {-1: 0, 0: 0, 1: 0}
r_count = {-1: 0, 0: 0, 1: 0}

print(l_dict)
print(r_dict)
for l_key, r_key in key_pairs:
    l_target = -l_key
    r_target = -r_key
    answer += len(r_dict[l_target]) - r_count[l_target]
    answer += len(l_dict[r_target]) - l_count[r_target]
    l_count[l_target] += 1
    r_count[r_target] += 1

print(answer)
