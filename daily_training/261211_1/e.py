n = int(input())
a_list = list(map(int, input().split()))
m = int(input())
b_list = list(map(int, input().split()))
l = int(input())
c_list = list(map(int, input().split()))
q = int(input())
x_list = list(map(int, input().split()))

sum_set = set()
for a in a_list:
    for b in b_list:
        for c in c_list:
            sum_set.add(a + b + c)

for x in x_list:
    if x in sum_set:
        print("Yes")
    else:
        print("No")
