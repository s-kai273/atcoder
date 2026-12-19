n, q = map(int, input().split())
card_dict = {i: {"y": 0, "r": 0} for i in range(1, n + 1)}

for _ in range(q):
    c, x = map(int, input().split())
    if c == 1:
        card_dict[x]["y"] += 1
    elif c == 2:
        card_dict[x]["r"] += 1
    else:
        answer = "Yes" if card_dict[x]["y"] >= 2 or card_dict[x]["r"] >= 1 else "No"
        print(answer)
