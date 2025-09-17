n, m = map(int, input().split())
A = list(map(int, input().split()))

def f(x):
    sum = 0
    
    while x != 1:
        sum += A[x - 1]

        if x % 2 == 0:
            x //= 2
        else:
            x -= 1

    sum += A[0]

    return sum

print(f(m))