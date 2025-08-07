a, b = input().split()
x , y = "", ""

for i in a:
    if not i.isdigit():
        break
    x += i

for i in b:
    if not i.isdigit():
        break
    y += i

print(int(x) + int(y))