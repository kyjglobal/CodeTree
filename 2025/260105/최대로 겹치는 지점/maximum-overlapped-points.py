n = int(input())
x = [0 for _ in range(101)]

for _ in range(n):
    a, b = map(int, input().split())

    for i in range(a, b + 1):
        x[i] += 1

print(max(x))
