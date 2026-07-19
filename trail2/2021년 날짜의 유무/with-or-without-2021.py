M, D = map(int, input().split())

def last_day_number(n):
    if n == 2:
        return 28
    elif n == 4 or n == 6 or n == 9 or n == 11:
        return 30
    return 31

def judge_day(m, d):
    if m <= 12 and d <= last_day_number(m):
        return 'Yes'
    return 'No'

print(judge_day(M, D))


# M, D = map(int, input().split())

# def x(M, D):
#     if M in [1, 3, 5, 7, 8, 10, 12]:
#         if 1 <= D <= 31:
#             return 'Yes'
#     elif M == 2:
#         if 1 <= D <= 28:
#             return 'Yes'
#     elif M in [4, 6, 9, 11]:
#         if 1 <= D <= 30:
#             return 'Yes'

#     return 'No'

# print(x(M, D))