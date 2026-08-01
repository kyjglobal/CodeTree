n, m = map(int, input().split())
A = []
B = []
a_pos = 0
b_pos = 0

for i in range(n):
    direction, x = input().split()
    x = int(x)

    for i in range(x):
        if direction == 'R':
            A.append(a_pos + 1)
            a_pos += 1

        elif direction == 'L':
            A.append(a_pos - 1)
            a_pos -= 1

for i in range(m):
    direction, x = input().split()
    x = int(x)

    for i in range(x):
        if direction == 'R':
            B.append(b_pos + 1)
            b_pos += 1

        elif direction == 'L':
            B.append(b_pos - 1)
            b_pos -= 1

answer = -1

for i in range(len(A)):
    if A[i] == B[i]:
        answer = i + 1
        break

print(answer)