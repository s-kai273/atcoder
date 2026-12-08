h, w = map(int, input().split())
s_list = [input() for _ in range(h)]
answer = "Yes"

for i in range(h):
    for j in range(w):
        if s_list[i][j] == ".":
            continue
        count = 0
        for dx, dy in [
            (0, 1),
            (0, -1),
            (1, 0),
            (-1, 0),
        ]:
            tx = i + dx
            ty = j + dy
            if 0 <= tx < h and 0 <= ty < w and s_list[tx][ty] == "#":
                count += 1
        if count != 2 and count != 4:
            answer = "No"
            break

print(answer)
