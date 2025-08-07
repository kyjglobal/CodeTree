n = int(input())
sum = 0

for i in range(n):
    x = int(input())
    sum += x

sum = str(sum)

print(sum[1:] + sum[0])