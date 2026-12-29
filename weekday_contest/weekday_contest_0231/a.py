a, p, q, t = map(int, input().split())
if t < a:
    print(p)
else:
    print(p + (t - a) * q)
