a, b = input().split()
index = -1

for i in range(len(a)):
    if a[i] == b:
        index = i
        break

if index >= 0:
    print(index)
else:
    print('No')    