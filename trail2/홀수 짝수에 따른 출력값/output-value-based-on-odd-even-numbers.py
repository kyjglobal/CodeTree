n = int(input())

def solution(n):
    if n % 2 == 0:
        if n == 2:
            return 2
        
        return solution(n - 2) + n

    else:
        if n == 1:
            return 1
        
        return solution(n - 2) + n

print(solution(n))