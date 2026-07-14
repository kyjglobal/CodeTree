a, b = map(int, input().split())

def judge_number(n):
    if n % 2 == 0:
        return False
    elif n % 10 == 5:
        return False
    elif n % 3 == 0 and n % 9 != 0:
        return False
    return True

cnt = 0

for i in range(a, b + 1):
    if judge_number(i):
        cnt += 1

print(cnt)

# a, b = map(int, input().split())

# def x(a, b):
#     cnt = 0

#     for i in range(a, b + 1):
#         if i % 2 == 0:
#             continue
#         elif i % 10 == 5:
#             continue
#         elif i % 3 == 0 and i % 9 != 0:
#             continue
#         cnt += 1

#     return cnt

# print(x(a, b))