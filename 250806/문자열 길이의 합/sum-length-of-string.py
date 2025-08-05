n = int(input())
sum = 0
cnt = 0

for i in range(n):
    x = input()
    
    if x[0] == 'a':
        cnt += 1
    
    sum += len(x)

print(sum, cnt)