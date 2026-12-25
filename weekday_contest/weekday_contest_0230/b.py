n, x = map(int, input().split())
menu_list = list()

for i in range(n):
    a, b = map(int, input().split())
    menu_list.append((i + 1, a, b))

menu_list.sort(key=lambda menu: (menu[2], -menu[0]), reverse=True)

answer = -1

for menu in menu_list:
    if menu[1] <= x:
        answer = menu[0]
        break

print(answer)
