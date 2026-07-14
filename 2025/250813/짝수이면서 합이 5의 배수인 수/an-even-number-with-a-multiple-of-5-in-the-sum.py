n = int(input())

def isEvenSum5(n):
    sum = n % 10 + n // 10

    if n % 2 == 0 and sum % 5 == 0:
        return True
    else:
        return False

if isEvenSum5(n):
    print('Yes')
else:
    print('No')