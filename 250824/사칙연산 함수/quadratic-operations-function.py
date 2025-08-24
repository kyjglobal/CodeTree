a, o, c = input().split()
a = int(a)
c = int(c)

def x(a, o, c):
    if o == '+':
        print(f"{a} + {c} = {a + c}")
    elif o == '-':
        print(f"{a} - {c} = {a - c}")
    elif o == '/':
        print(f"{a} / {c} = {a // c}")
    elif o == '*':
        print(f"{a} * {c} = {a * c}")
    else:
        print('False')
    
x(a, o, c)