n = int(input())
s = input()
t = input()

count = 0

for i in range(1, n):
    s_num = int(s, 2)
    if s_num | (s_num >> i) == int(t, 2):
        count += 1

print(count)
