n, m = map(int, input().split())
a = list(map(int, input().split()))

def solution():
    global a
    sum1 = 0
    x, y = map(int, input().split())

    for i in range(x - 1, y):
        sum1 += a[i]

    return sum1

for i in range(m):
    print(solution())