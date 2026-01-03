n, k = map(int, input().split())
space = [0 for _ in range(n)]

for i in range(k):
    a, b = map(int, input().split())
    
    for i in range(a - 1, b):
        space[i] += 1

print(max(space))