A = input()

def x(A):
    cnt = 0
    CheckDiff = []

    for i in A:
        if i not in CheckDiff:
            cnt += 1
            CheckDiff.append(i)

    if cnt >= 2:
        print('Yes')
    else:
        print('No')

x(A)