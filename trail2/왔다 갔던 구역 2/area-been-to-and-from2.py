# 구역
n = int(input())
zone = [0] * (2001)
current_pos = 1001

for _ in range(n):
    x, rl = input().split()
    x = int(x)

    if rl == 'R':
        for i in range(current_pos, current_pos + x):
            zone[i] += 1
        current_pos += x

    if rl == "L":
        for i in range(current_pos - x, current_pos):
            zone[i] += 1
        current_pos -= x

cnt = 0

for i in zone:
    if i >= 2:
        cnt += 1
print(cnt)
