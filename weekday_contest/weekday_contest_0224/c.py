n, m = map(int, input().split())
input_dict = dict()
output_dict = dict()

for _ in range(n):
    p, x = map(int, input().split())
    input_dict[p] = x

for _ in range(m):
    q, y = map(int, input().split())
    output_dict[q] = y

a, b, c = 0, 0, 0

for in_key in input_dict.keys():
    if in_key not in output_dict:
        a += 1
    elif input_dict[in_key] != output_dict[in_key]:
        b += 1

for out_key in output_dict.keys():
    if out_key not in input_dict:
        c += 1

print(f"{a} {b} {c}")
