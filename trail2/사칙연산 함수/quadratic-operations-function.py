a, o, c = input().split()
a = int(a)
c = int(c)

def plus(x, y):
    return x + y

def minus(x, y):
    return x - y

def times(x, y):
    return x * y

def divide(x, y):
    return x // y

if o == '+':
    print(a, "+", c, "=", plus(a, c))
elif o == '-':
    print(a, "-", c, "=", minus(a, c))
elif o == '*':
    print(a, "*", c, "=", times(a, c))
elif o == '/':
    print(a, "/", c, "=", divide(a, c))
else:
    print("False")
    
# a, o, c = input().split()
# a = int(a)
# c = int(c)

# def x(a, o, c):
#     if o == '+':
#         print(f"{a} + {c} = {a + c}")
#     elif o == '-':
#         print(f"{a} - {c} = {a - c}")
#     elif o == '/':
#         print(f"{a} / {c} = {a // c}")
#     elif o == '*':
#         print(f"{a} * {c} = {a * c}")
#     else:
#         print('False')
    
# x(a, o, c)