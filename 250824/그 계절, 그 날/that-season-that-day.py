y, m, d = map(int, input().split())

def x(y, m, d):
    # 윤년일 때 True, 아닐 때 False
    tf = True
    if (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0):
        tf = True
    else:
        tf = False

    # 실제 존재하는 월/일인지 체크
    tf2 = False
    if m in [1, 3, 5, 7, 8, 10, 12]:
        if 1 <= d <= 31:
            tf2 = True

    elif m == 2:
        if tf == True: # 윤년일 때
            if 1 <= d <= 29:
                tf2 = True
        else:
            if 1 <= d <= 28:
                tf2 = True

    elif m in [4, 6, 9, 11]:
        if 1 <= d <= 30:
            tf2 = True
    
    if tf2 == False:
        return -1
    else:
        if m in [3, 4, 5]:
            return 'Spring'
        elif m in [6, 7, 8]:
            return 'Summer'
        elif m in [9, 10, 11]:
            return 'Fall'
        elif m in [12, 1, 2]:
            return 'Winter'

print(x(y, m, d))