n = int(input())

def f(x):
    if x == 1:
        return 0

    if x % 2 == 0:
        return f(x // 2) + 1
    else:
        return f(x * 3 + 1) + 1

print(f(n))