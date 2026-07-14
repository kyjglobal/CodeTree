n = int(input())
arr1 = list(map(int, input().split()))
arr2 = []

for i in range(len(arr1)):
    arr2.append(arr1[i])

    if i % 2 == 0:
        arr2.sort()
        print(arr2[i // 2], end=" ")