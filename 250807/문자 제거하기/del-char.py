s = input()
arr1 = list(s)

while len(arr1) != 1:
    x = int(input())

    if x >= len(arr1):
        arr1.pop()
    else:
        arr1.pop(x)

    print("".join(arr1))