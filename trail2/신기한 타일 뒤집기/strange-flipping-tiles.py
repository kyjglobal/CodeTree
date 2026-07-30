n = int(input())

OFFSET = 100001
MAX_SIZE = 200001

cur_pos = OFFSET
tiles = [0] * MAX_SIZE

for _ in range(n):
    x, direction = input().split()
    x = int(x)

    if direction == "R":
        start = cur_pos
        end = cur_pos + x - 1

        for i in range(start, end + 1):
            tiles[i] = 2    # 검은색: 2 

        cur_pos = end
    else:
        start = cur_pos - x + 1
        end = cur_pos

        for i in range(start, end + 1):
            tiles[i] = 1    # 흰색: 1

        cur_pos = start

w, b = 0, 0

for i in tiles:
    if i == 1:
        w += 1
    elif i == 2:
        b += 1

print(w, b)