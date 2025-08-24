n1, n2 = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

k = n1 - n2 + 1 

def x(a, b, k):
    for i in range(k + 1):
        tf = True
        for j in range(len(b)):
            if b[j] != a[j + i]:
                tf = False
                break
                
        if tf == True:
            return 'Yes'
    return 'No'

print(x(a, b, k))