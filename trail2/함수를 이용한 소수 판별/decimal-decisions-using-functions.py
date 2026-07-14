a, b = map(int, input().split())

def is_prime(n):
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True

total_sum = 0

for i in range(a, b + 1):
    if is_prime(i):
        total_sum += i

print(total_sum)


























































# a, b = map(int, input().split())

# def x(a, b):
#     sum = 0 
#     for i in range(a, b + 1):
#         isdigit = True
        
#         for j in range(2, int(i ** 0.5) + 1):
#             if i % j == 0:
#                 isdigit = False
        
#         if isdigit == True:
#             sum += i

#     return sum

# print(x(a, b))