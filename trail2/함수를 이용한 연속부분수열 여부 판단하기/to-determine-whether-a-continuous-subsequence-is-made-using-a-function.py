n1, n2 = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

def is_same(a, b):
    for i in range(n1 - n2 + 1):
        is_match = True
        for j in range(n2):
            if a[i + j] != b[j]:
                is_match = False
                break

        if is_match:
            return True
    return False

if is_same(a, b):
    print('Yes')
else:
    print('No')
    
# n1, n2 = map(int, input().split())
# a = list(map(int, input().split()))
# b = list(map(int, input().split()))

# def x(a, b):
#     for i in range(len(a) - len(b) + 1):
#         is_match = True  
#         for j in range(len(b)):
#             if b[j] != a[i + j]: 
#                 is_match = False
#                 break  
        
#         if is_match:
#             return 'Yes' 
#     return 'No'

# print(x(a, b))