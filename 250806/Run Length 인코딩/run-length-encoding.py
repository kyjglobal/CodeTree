A = input()
x = []
cnt = 1
sum = 0

for i in range(len(A) - 1):
    if A[i] != A[i + 1]:
        x.append(A[i])
        x.append(cnt)
        cnt = 0
    cnt += 1

for i in range(len(x)):
    if i % 2 != 0:
        sum += int(x[i])

x.append(A[sum])
x.append(len(A) - sum)

s = ""

for i in x:
    s += str(i)

print(len(s))
print(s)
