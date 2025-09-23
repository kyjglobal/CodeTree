a, b, c = map(int, input().split())
product = a * b * c

def f(x):
    if x // 10 == 0:
        return x
    else:
        return f(x // 10) + (x % 10)

print(f(product))    