s = input()
arr1 = list(s)
a, b = arr1[1], arr1[0]

for i in range(len(arr1)):
    if arr1[i] == a:
        arr1[i] = arr1[0]
    
print("".join(arr1))