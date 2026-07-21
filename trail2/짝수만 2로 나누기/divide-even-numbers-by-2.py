n = int(input())
a = list(map(int, input().split()))

def modify(n, arr):
    for i in range(n):
        if arr[i] % 2 == 0:
            arr[i] = arr[i] // 2
    
modify(n, a)

for i in range(n):
    print(a[i], end=" ")