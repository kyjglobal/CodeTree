OFFSET = 100
SIZE = 201

n = int(input())
board = [[0] * SIZE for _ in range(SIZE)]

for _ in range(n):
    x, y = map(int, input().split())
    for row in range(y , y + 8):
        for col in range(x, x + 8):
            board[row + OFFSET][col + OFFSET] = 1

count = 0
for i in range(SIZE):
    for j in range(SIZE):
        if board[i][j] == 1:
            count += 1

print(count)