n = int(input())
arr1 = [input() for _ in range(n)]
x = input()
cnt = 0
sum = 0

for i in arr1:
    if x == i[0]:
        cnt += 1
        sum += len(i)

print(f"{cnt} {sum / cnt:.2f}")