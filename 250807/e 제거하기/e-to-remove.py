s = input()
arr1 = list(s)

for i in range(len(arr1)):
    if arr1[i] == 'e':
        arr1.pop(i)
        break

print("".join(arr1))