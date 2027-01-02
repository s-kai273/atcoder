s1, v1 = input().split()
s2, v2 = input().split()

if int(v1) > int(v2):
    print(s1)
elif int(v1) < int(v2):
    print(s2)
else:
    print("DRAW")
