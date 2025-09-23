n = int(input())

def f(x):
    if x == 1:
        return 2
    elif x == 2:
        return 4

    return (f(x - 1) * f(x - 2)) % 100

print(f(n))