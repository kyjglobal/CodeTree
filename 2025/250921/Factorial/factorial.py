n = int(input())

def f(x):
    if x == 0:
        return 1
    elif x == 1:
        return 1

    return x * f(x - 1)

print(f(n))