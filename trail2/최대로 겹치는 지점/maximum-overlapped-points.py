# 지점
n = int(input())
spot = [0] * 101

for _ in range(n):
    a, b = map(int, input().split())
    
    for i in range(a, b + 1):
        spot[i] += 1

print(max(spot))