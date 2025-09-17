text = input()
pattern = input()

def f(arr1, arr2):
    for i in range(len(arr1) - len(arr2) + 1):
        if arr1[i : i + len(arr2)] == arr2:
            return i
    return -1

print(f(text, pattern))        