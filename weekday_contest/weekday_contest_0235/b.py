n, c = map(int, input().split())

scount = 0
vc_count = c

for _ in range(n):
    p, t = map(int, input().split())
    if t == 1:
        scount += 1
        vc_count += p // 10
    else:
        if (100 - p) // 10 <= vc_count:
            scount += 1
            vc_count -= (100 - p) // 10

print(f"{scount} {vc_count}")
