OFFSET = 100
SIZE = 201

n = int(input())
board = [[0] * SIZE for _ in range(SIZE)]
color = 0

for i in range(n):
    if i % 2 == 0:
        color = 1 # red
    elif i % 2 != 0:
        color = 2 # blue
    
    x1, y1, x2, y2 = map(int, input().split())
    for y in range(y1, y2):
        for x in range(x1, x2):
            board[y][x] = color

count = 0
for i in range(SIZE):
    for j in range(SIZE):
        if board[i][j] == 2:
            count += 1

print(count)