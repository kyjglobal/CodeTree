s = input()
check_ab = False
check_ee = False

for i in range(len(s) - 1):
    if s[i:i+2] == 'ab':
        check_ab = True
    if s[i:i+2] == 'ee':
        check_ee = True

if check_ee == True:
    print('Yes', end=" ")
else:
    print('No', end=" ")

if check_ab == True:
    print('Yes', end=" ")
else:
    print('No', end=" ")