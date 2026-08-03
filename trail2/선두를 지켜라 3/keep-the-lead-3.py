n, m = map(int, input().split())
A = [0]
B = [0]
rank = [0]

def pos(n, arr1):
    cur_pos = 0

    for _ in range(n):
        v, t = map(int, input().split())
        
        for i in range(t):
            cur_pos += v
            arr1.append(cur_pos)

pos(n, A)
pos(m, B)
count = 0

for i in range(1, len(A)):
    if A[i] > B[i]:
        rank.append(1)
    elif A[i] < B[i]:
        rank.append(2)
    else:
        rank.append(0)

    if rank[-1] != rank[-2]:
        count += 1

print(count)