nums_of_days = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
m1, d1, m2, d2 = map(int, input().split())

def count_days(m, d):
    total_days = 0

    for i in range(1, m):
        total_days += nums_of_days[i]

    total_days += d
    return total_days

start_total_days = count_days(m1, d1)
end_total_days = count_days(m2, d2)

answer = end_total_days - start_total_days + 1

print(answer)