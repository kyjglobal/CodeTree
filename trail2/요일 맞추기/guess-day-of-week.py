m1, d1, m2, d2 = map(int, input().split())
days = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
week = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

def count(m, d):
    total_count = 0

    for i in range(1, m):
        total_count += days[i]

    return total_count + d

answer = count(m2, d2) - count(m1, d1)

if answer >= 0:
    print(week[answer % 7])
else:
    print(week[-(-answer % 7)])

