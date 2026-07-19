y, m, d = map(int, input().split())

def leaf_year(y):
    if (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0):
        return True
    return False

def last_day_number(y, m):
    if m == 2:
        if leaf_year(y):
            return 29
        else:
            return 28
    if m == 4 or m == 6 or m == 9 or m == 11:
        return 30
    return 31

def judge_day(y, m, d):
    if m <= 12 and d <= last_day_number(y, m):
        return True
    return False

def judge_season(y, m, d):
    if not judge_day(y, m, d):
        return -1
    else:
        if 3 <= m <= 5:
            return 'Spring'
        elif 6 <= m <= 8:
            return 'Summer'
        elif 9 <= m <= 11:
            return 'Fall'
        return 'Winter'

print(judge_season(y, m, d))

# y, m, d = map(int, input().split())

# def x(y, m, d):
#     # 윤년일 때 True, 아닐 때 False
#     tf = True
#     if (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0):
#         tf = True
#     else:
#         tf = False

#     # 실제 존재하는 월/일인지 체크
#     tf2 = False
#     if m in [1, 3, 5, 7, 8, 10, 12]:
#         if 1 <= d <= 31:
#             tf2 = True

#     elif m == 2:
#         if tf == True: # 윤년일 때
#             if 1 <= d <= 29:
#                 tf2 = True
#         else:
#             if 1 <= d <= 28:
#                 tf2 = True

#     elif m in [4, 6, 9, 11]:
#         if 1 <= d <= 30:
#             tf2 = True
    
#     if tf2 == False:
#         return -1
#     else:
#         if m in [3, 4, 5]:
#             return 'Spring'
#         elif m in [6, 7, 8]:
#             return 'Summer'
#         elif m in [9, 10, 11]:
#             return 'Fall'
#         elif m in [12, 1, 2]:
#             return 'Winter'

# print(x(y, m, d))