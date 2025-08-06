a, b = input().split()

arr1 = list(a)
arr2 = list(b)

arr2[:2] = arr1[:2]

print("".join(arr2))