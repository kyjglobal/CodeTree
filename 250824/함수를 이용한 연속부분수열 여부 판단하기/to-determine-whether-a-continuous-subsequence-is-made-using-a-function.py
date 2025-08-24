n1, n2 = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

k = n1 - n2 + 1 

def x(a, b, k):
    for i in range(k):
        tf = True
        for j in range(len(b)):
            if b[j] == a[j + i]:
                tf = False
                
    if tf == True:
        return 'Yes'
    else:
        return 'No'

print(x(a, b, k))