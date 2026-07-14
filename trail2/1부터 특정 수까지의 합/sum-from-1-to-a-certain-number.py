n = int(input())

def solution(n):
    total_sum = 0

    for i in range(n + 1):
        total_sum += i

    return total_sum // 10

print(solution(n))
