a, b, c, d = map(int, input().split())
elapsed_time = 0

while True:
    if a == c and b == d:
        break

    b += 1

    if b == 60:
        b = 0
        a += 1

    elapsed_time += 1

print(elapsed_time)