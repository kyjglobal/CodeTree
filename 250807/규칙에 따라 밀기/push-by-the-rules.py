A = input()
C = input()

arr_C = list(C)

for i in range(len(arr_C)):
    if arr_C[i] == 'L':
        A = A[1:] + A[0]
    else:
        A = A[-1] + A[:-1]

print(A)