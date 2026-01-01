d, h, m = map(int, input().split())

def count_minutes(a, b, c):
    count_minutes = 0

    count_minutes += (a - 1) * 24 * 60 + b * 60 + c

    return count_minutes

start_time = count_minutes(11, 11, 11)
end_time = count_minutes(d, h, m)
diff = end_time - start_time

if diff < 0:
    print(-1)
else:
    print(diff)