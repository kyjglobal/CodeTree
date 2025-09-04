A = input()

def x(A):
    A = list(A)
    for i in range(len(A) // 2):
        if A[i] != A[-1 - i]:
            return False
    return True

if x(A):
    print('Yes')
else:
    print('No')