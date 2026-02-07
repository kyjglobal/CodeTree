n, k = map(int, input().split())

def solution(n, k):
    blocks = [0 for _ in range(n)]
    
    for _ in range(k):
        a, b = map(int, input().split())

        for i in range(a - 1, b):
            blocks[i] += 1

    return max(blocks)

print(solution(n, k))