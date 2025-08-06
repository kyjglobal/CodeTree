s, q = input().split()
q = int(q)
arr1 = list(s)

for _ in range(q):
    x, a, b = input().split()

    if x == '1':
        a, b = int(a), int(b)
        s1, s2 = arr1[a - 1], arr1[b - 1]
        arr1[a - 1], arr1[b - 1] = s2, s1
        print("".join(arr1))
    
    else:
        for i in range(len(arr1)):
            if arr1[i] == a:
                arr1[i] = b
        print("".join(arr1))    