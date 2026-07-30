n = int(input())

OFFSET = 100000
MAX_SIZE = 200001

cur_pos = OFFSET
white_cnt = [0] * MAX_SIZE
black_cnt = [0] * MAX_SIZE
color = [0] * MAX_SIZE # 검은색: 1 , 흰색: 2, 회색: 3

for _ in range(n):
    x, direction = input().split()
    x = int(x)

    if direction == 'R':
        start = cur_pos
        end = cur_pos + x

        for i in range(start, end):
            if color[i] == 3:
                continue
 
            color[i] = 1
            black_cnt[i] += 1

            if white_cnt [i] >= 2 and black_cnt[i] >= 2:
                color[i] = 3
        cur_pos = end - 1

    else:
        start = cur_pos - x + 1
        end = cur_pos + 1
    
        for i in range(start, end):
            if color[i] == 3:
                continue

            color[i] = 2
            white_cnt[i] += 1

            if white_cnt[i] >= 2 and black_cnt[i] >= 2:
                color[i] = 3
        cur_pos = start

white = 0
black = 0
gray = 0

for i in color:
    if i == 1:
        black += 1
    elif i == 2:
        white += 1
    elif i == 3:
        gray += 1

print(white, black, gray)