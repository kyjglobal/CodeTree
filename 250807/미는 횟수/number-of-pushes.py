a = input()
b = input()

same_check = False
cnt = 0

for i in range(len(a) - 1):
    a = a[-1] + a[:-1]

    cnt += 1

    if a == b:
        same_check = True
        break 

if same_check == False:
    print(-1)
else:
    print(cnt)