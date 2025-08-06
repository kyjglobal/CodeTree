s = input()
arr1 = list(s)

for i in range(len(arr1)):
    if 'A' <= arr1[i] <= 'z':
        print(arr1[i].upper(), end="")
