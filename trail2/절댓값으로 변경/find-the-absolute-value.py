n = int(input())
a = list(map(int, input().split()))

def solution(n, arr):
    for i in range(n):
        if arr[i] < 0:
            arr[i] *= -1

solution(n, a)

for i in a:
    print(i, end=" ")    