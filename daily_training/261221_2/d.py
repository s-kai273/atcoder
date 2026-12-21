n, m = map(int, input().split())
bird_info_list = [[0, 0] for _ in range(m + 1)]

for _ in range(n):
    a, b = map(int, input().split())
    bird_info_list[a][0] += 1
    bird_info_list[a][1] += b

for bi in bird_info_list[1:]:
    print(bi[1] / bi[0])
