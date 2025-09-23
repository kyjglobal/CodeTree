n = int(input())

def f(x):
    if x == 1:
        return 1
    elif x == 2:
        return 2

    return f(int(x / 3)) + f(x - 1)

print(f(n))