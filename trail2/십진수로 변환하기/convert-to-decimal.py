lst = list(map(int, input()))
num = 0

for i in range(len(lst)):
    num = num * 2 + lst[i]

print(num)