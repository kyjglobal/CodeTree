n = int(input())

def f(x):
    if x % 2 == 0:
        if x == 2:
            return 2
        else:
            return f(x - 2) + x
    else:
        if x == 1:
            return 1
        else:
            return f(x - 2) + x

print(f(n))