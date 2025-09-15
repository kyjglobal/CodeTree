a, b = map(int, input().split())

def x(a, b):
    if a > b:
        a *= 2
        b += 10
    else:
        a += 10
        b *= 2

    return a, b

a, b = x(a, b)
print(a, b)