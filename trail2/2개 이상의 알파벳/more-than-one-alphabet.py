a = input()

def solution(arr):
    if len(arr) < 2:
        return False

    for i in range(len(arr)):
        if arr[i] != arr[0]:
            return True

if solution(a):
    print('Yes')
else:
    print('No')