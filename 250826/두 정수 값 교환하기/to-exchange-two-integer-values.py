n, m = map(int, input().split())

def x(n, m):
    n, m = m, n
    return n, m

n, m = x(n, m)
print(n, m)