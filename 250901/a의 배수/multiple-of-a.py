n, a = map(int, input().split())
k = 1

while k <= n:
    if k % a == 0:
        print(1)
    else:
        print(0)
    
    k += 1