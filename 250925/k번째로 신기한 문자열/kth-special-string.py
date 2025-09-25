n, k, t = input().split()
n, k ,t = int(n), int(k), list(str(t))

arr = []

for _ in range(n):
    s = input()
    list_s = list(s)
    
    TF = True

    for i in range(len(t)):
        if t[i] != list_s[i]:
            TF = False

    if TF == True:
        arr.append(s)

arr.sort()
print(arr[k - 1])