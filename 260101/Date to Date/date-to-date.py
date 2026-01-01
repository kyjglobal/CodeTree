nums_of_days = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
a, b, c, d = map(int, input().split())

elapsed_time = 0
elapsed_time += (nums_of_days[a] - b + 1) + d

while a + 1 < c:
    elapsed_time += nums_of_days[a]
    a += 1

print(elapsed_time)