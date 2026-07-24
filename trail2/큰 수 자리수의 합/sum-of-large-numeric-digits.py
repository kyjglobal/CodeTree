a, b ,c = map(int, input().split())
n = a * b * c

def solution(n):
    if n < 10:
        return n

    return solution(n // 10) + n % 10

print(solution(n))