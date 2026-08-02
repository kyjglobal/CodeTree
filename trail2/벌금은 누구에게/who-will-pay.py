n, m, k = map(int, input().split())
students = [0] * (n + 1) # 1번부터 시작 0 1 2 3 4 5
answer = -1

for _ in range(m):
    x = int(input())
    students[x] += 1

    if students[x] == k:
        answer = x
        break

print(answer)