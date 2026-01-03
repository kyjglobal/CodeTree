n = int(input())
x = [0 for _ in range(201)]

for i in range(n):
    a, b = map(int, input().split())
    a += 100
    b += 100

    for i in range(a, b):
        x[i] += 1

print(max(x))