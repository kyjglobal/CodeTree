n = int(input())

def solution(n):
    segment = [0 for _ in range(201)]

    for i in range(n):
        a, b = map(int, input().split())
        a += 100
        b += 100

        for i in range(a, b):
            segment[i] += 1

    return max(segment)

print(solution(n))