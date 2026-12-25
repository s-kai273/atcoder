n = int(input())
pair_dict = dict()

for _ in range(n):
    a, b = map(int, input().split())
    pair_dict.setdefault((a, b), 0)
    pair_dict.setdefault((b, a), 0)
    pair_dict[(a, b)] += 1

verified = set()
answer = 0
for a, b in pair_dict.keys():
    if (a, b) in verified:
        continue
    answer += pair_dict[(a, b)] * pair_dict[(b, a)]
    verified.add((a, b))
    verified.add((b, a))

print(answer)
