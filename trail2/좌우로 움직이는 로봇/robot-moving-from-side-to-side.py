n, m = map(int, input().split())
A = [0]
B = [0]

def solution1(n, arr1):
    cur_pos = 0

    for _ in range(n):
        x, direction = input().split()
        x = int(x)

        if direction == 'R':
            for _ in range(x):
                cur_pos += 1
                arr1.append(cur_pos)
        else:
            for _ in range(x):
                cur_pos -= 1
                arr1.append(cur_pos)

solution1(n, A)
solution1(m, B)

max_len = max(len(A), len(B))
count = 0

for i in range(1, max_len):
    a1, b1, a2, b2 = 0, 0, 0, 0 
    
    if i < len(A):
        a1 = A[i]
    else:
        a1 = A[-1]

    if i < len(B):
        b1 = B[i]
    else:
        b1 = B[-1]

    if i - 1 < len(A):
        a2 = A[i - 1]
    else:
        a2 = A[-1]

    if i - 1 < len(B):
        b2 = B[i - 1]
    else:
        b2 = B[-1]

    if a2 != b2 and a1 == b1:
        count += 1

print(count)

        

    
        
