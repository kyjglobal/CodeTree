a, b = map(int, input().split())

def x(a, b):
    cnt = 0

    for i in range(a, b + 1):
        isdigit = True
        for j in range(2, int(i ** 0.5) + 1):
            if i % j == 0:
                isdigit = False

        sum = 0
        for j in str(i):
            sum += int(j)

        if sum % 2 != 0:
            isdigit = False

        if isdigit == True:
            cnt += 1

    return cnt

print(x(a, b))        