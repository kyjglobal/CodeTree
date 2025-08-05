n = int(input())
x = [[0] * n for _ in range(n)]
cnt = 1
check = True

for i in range(n - 1, -1, -1):
    if check == False:
        for j in range(n):
            x[j][i] = cnt
            cnt += 1
        check = True
    else:
        for j in range(n - 1, -1, -1):
            x[j][i] = cnt
            cnt += 1
        check = False

for i in x:
    print(*i)