n = int(input())
a_list = list(map(int, input().split()))
level_list = list()

for a in a_list:
    if a >= 70:
        level_list.append("H")
    elif 30 <= a <= 69:
        level_list.append("M")
    else:
        level_list.append("S")

print("".join(level_list))
