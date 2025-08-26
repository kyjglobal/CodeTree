n = int(input())
arr = list(map(int, input().split()))

def x(arr, n):
    if arr[n] % 2 == 0:
        arr[n] //= 2
    
for i in range(n):
    x(arr, i)

print(*arr)
    