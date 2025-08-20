a, b = map(int, input().split())

def x(a, b):
    cnt = 0

    for i in range(a, b + 1):
        check = False
        i = str(i)
        
        for j in i:
            if j == '3' or j == '6' or j == '9':
                check = True

        i = int(i)

        if i % 3 == 0:
            check = True

        if check == True:
            cnt += 1

    return cnt

print(x(a, b))