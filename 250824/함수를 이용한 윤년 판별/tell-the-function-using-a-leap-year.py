y = int(input())

def x(y):
    if y % 4 != 0:
        return False
    elif y % 100 == 0 and y % 400 != 0:
        return False
    else:
        return True

if x(y) == True:
    print('true')
else:
    print('false')        