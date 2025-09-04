a, b = map(int, input().split())

def x(a, b):
    if a > b:
        a += 25
        b *= 2
        return a, b
    else:
        a *= 2
        b += 25
        return a, b

a, b = x(a, b)
print(a, b)