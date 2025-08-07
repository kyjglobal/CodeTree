a, b = input().split()
x = int(a) + int(b)
x = str(x)
cnt = 0

for i in x:
    if i == '1':
        cnt += 1

print(cnt)