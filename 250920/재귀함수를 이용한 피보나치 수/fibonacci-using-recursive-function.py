N = int(input())

def fibo(x):
    if x == 1:
        return 1
    elif x == 2:
        return 1

    return fibo(x - 2) + fibo(x - 1)

print(fibo(N))