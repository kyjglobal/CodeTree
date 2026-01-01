num_of_days = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
m1, d1, m2, d2 = map(int, input().split())

def count_days(m, d):
    total_days = 0

    for i in range(1, m):
        total_days += num_of_days[i]

    total_days += d
    
    return total_days

x = count_days(m2, d2) - count_days(m1, d1)

if x < 0:
    x = (x * (-1)) % 7
    print(days[x * -1])
else:
    x %= 7
    print(days[x])