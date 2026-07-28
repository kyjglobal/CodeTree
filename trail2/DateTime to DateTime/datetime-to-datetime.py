a, b, c = map(int, input().split())

def solution(a, b, c):
    return a * 24 * 60 + b * 60 + c

answer = solution(a, b, c) - solution(11, 11, 11)

if answer < 0:
    print(-1)
else:
    print(answer)