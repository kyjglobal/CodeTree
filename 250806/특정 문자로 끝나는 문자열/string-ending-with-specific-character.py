arr1 = [input() for _ in range(11)]
cnt = 0

for i in arr1:
    if arr1[-1] == i[-1] and i != arr1[-1]:
        print(i)
        cnt += 1

if cnt == 0:
    print('None')