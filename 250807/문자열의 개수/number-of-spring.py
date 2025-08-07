cnt = 0
arr1 = []

while True:
    x = input()

    if x == '0':
        break

    cnt += 1

    if cnt % 2 != 0:
        arr1.append(x)

print(cnt)

for i in arr1:
    print(i)