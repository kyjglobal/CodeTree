n = int(input())

def solution(n):
    segment = [0 for _ in range(100)]

    for i in range(n):
        a, b = map(int, input().split())

        for i in range(a - 1, b):
            segment[i] += 1
    
    return max(segment)

print(solution(n))
            