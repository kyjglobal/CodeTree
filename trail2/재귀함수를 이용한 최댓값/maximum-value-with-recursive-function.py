n = int(input())
a = list(map(int, input().split()))

def solution(n):
    if n == 0:
        return a[0]

    return max(solution(n - 1), a[n])

print(solution(n - 1))
