x = input()
ch_list = sorted(x)

fi = 0
for i, ch in enumerate(ch_list):
    if ch != "0":
        fi = i
        break

print("".join([ch_list[fi]] + ch_list[:fi] + ch_list[fi + 1 :]))
