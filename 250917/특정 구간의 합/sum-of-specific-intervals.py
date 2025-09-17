n, m = map(int, input().split())
A = list(map(int, input().split()))

def f(x):
    for _ in range(x):
        sum = 0
        a1, a2 = map(int, input().split())

        for i in range(a1 - 1, a2):
            sum += A[i]

        print(sum)

f(m)