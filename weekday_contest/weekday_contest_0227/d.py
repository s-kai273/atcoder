n = int(input())
a_list = list(map(int, input().split()))

pos_list = list()
cur_pos = 0

for a in a_list:
    cur_pos += a
    pos_list.append(cur_pos)

num_dict = {0: 0}

for pos in pos_list:
    num_dict[pos] = num_dict.get(pos, 0) + 1

cur_num_dict = {0: 0}
max_count = 0
for pos in pos_list:
    cur_num_dict[pos] = cur_num_dict.get(pos, 0) + 1
    count = cur_num_dict[0] + (num_dict[pos] - cur_num_dict[pos])
    max_count = max(max_count, count)

print(max_count)
