OFFSET = 100
SIZE = 201

n = int(input())
board = [[0] * SIZE for _ in range(SIZE)]

def solution():
    x1, y1, x2, y2 = map(int, input().split())
    for y in range(y1, y2):
        for x in range(x1, x2):
            board[y + OFFSET][x + OFFSET] = 1

for _ in range(n):
    solution()

count = 0
for i in range(SIZE):
    for j in range(SIZE):
        if board[i][j] == 1:
            count += 1

print(count)


