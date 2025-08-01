a = list(map(int, input().split()))
b = list(map(int, input().split()))

print(f"{sum(a)/4:.1f} {sum(b)/4:.1f}")

for i in range(4):
    print(f"{(a[i] + b[i]) / 2:.1f}", end=" ")
print()

print(f"{(sum(a) + sum(b)) / 8:.1f}")