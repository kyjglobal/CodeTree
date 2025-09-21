n = int(input())
arr = list(map(int, input().split()))

def max_value(arr):
    if len(arr) == 1:
        return arr[0]

    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    max_left = max_value(left_half)
    max_right = max_value(right_half)

    if max_left > max_right:
        return max_left
    else:
        return max_right

print(max_value(arr))