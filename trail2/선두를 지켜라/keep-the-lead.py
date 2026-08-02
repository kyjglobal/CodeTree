a, b = map(int, input().split())
A, B = [], []

def add_location(n, arr1):
    cur_pos = 0

    for _ in range(n):
        v,t = map(int, input().split())
        
        for i in range(t):
            cur_pos += v
            arr1.append(cur_pos)

add_location(a, A)
add_location(b, B)

count = 0
sequence = [0] * len(A)

# first = 1 : A
# first = 2 : B

for i in range(len(A)):
    if A[i] > B[i]:
        sequence[i] = 1
    elif A[i] < B[i]:
        sequence[i] = 2
    else:
        if i == 0:
            sequence[i] =0
        else:
            sequence[i] = sequence[i - 1]

    if sequence[i] != sequence[i - 1]:
        count += 1

print(count - 1)