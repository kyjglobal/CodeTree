num_of_days = [0, 31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
m1, d1, m2, d2 = map(int, input().split())
A = input()

def count_days(m, d):
    total_days = 0

    for i in range(1, m):
        total_days += num_of_days[i]

    total_days += d
    
    return total_days

diff =  count_days(m2, d2) - count_days(m1, d1)

target_index = 0
for i in range(len(days)):
    if days[i] == A:
        target_index = i
        break

ans_count = 0

for i in range(diff + 1):
    current_day_index = i % 7

    if current_day_index == target_index:
        ans_count += 1

print(ans_count)