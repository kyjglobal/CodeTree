A = input()
B = input()

arr1 = list(A)

while True:
    remove_check = False
    for i in range(len(arr1) - len(B) + 1):
        if "".join(arr1[i:i + len(B)]) == B:
            for _ in range(len(B)):
                arr1.pop(i)
            remove_check = True
            break
    if not remove_check:
        break

print("".join(arr1))