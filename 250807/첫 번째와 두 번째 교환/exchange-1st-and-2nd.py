a = input()
arr1 = list(a)

x = arr1[0]
y = arr1[1]

for i in range(len(arr1)):
    if arr1[i] == arr1[0]:
        print(arr1[1],end="")
    elif arr1[i] == arr1[1]:
        print(arr1[0],end="")
    else:
        print(arr1[i],end="")
        

