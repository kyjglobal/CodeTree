a, b, c, d = map(int, input().split())
elapsed_time = 0

while True:
    if a == 4 and b == 1:
        break

    b += 1

    if b == 60:
        b = 0
        a += 1

    elapsed_time += 1

print(elapsed_time)