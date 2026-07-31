# 0 : x1 
# 1 : y1 
# 2 : x2 
# 3 : y4

A = list(map(int, input().split()))
B = list(map(int, input().split()))
M = list(map(int, input().split()))

def get_area(arr):
    return (arr[0] - arr[2]) * (arr[1] - arr[3])

def get_overlap_area(arr1, arr2):
    overlap_area = 0

    overlap_x = max(0, (min(arr1[2], arr2[2]) - max(arr1[0], arr2[0])))
    overlap_y = max(0, (min(arr1[3], arr2[3]) - max(arr1[1], arr2[1])))
    
    overlap_area += overlap_x * overlap_y

    return overlap_area

a = get_area(A)
b = get_area(B)

print(a + b - get_overlap_area(A, M) - get_overlap_area(B, M))