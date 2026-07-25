n = int(input())
a = list(map(int, input().split()))
b = []

a.sort()

for i in range(n):
    b.append(a[i] + a[2 * n - i - 1])

print(max(b))