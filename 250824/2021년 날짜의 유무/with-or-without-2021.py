M, D = map(int, input().split())

def x(M, D):
    if M == (1 or 3 or 5 or 7 or 8 or 10 or 12):
        if 1 <= D <= 31:
            return 'Yes'
    elif M == 2: 
        if 1 <= D <= 28:
            return 'Yes'
    else:
        if 1 <= D <= 30:
            return 'Yes'

    return 'No'

print(x(M, D))