import math

n = int(input())
nums = list(map(int, input().split()))

def f(arr):
    if len(arr) == 1:
        return arr[0]

    mid = len(arr) // 2

    arr_left = arr[:mid]
    arr_right = arr[mid:]

    return (f(arr_left) * f(arr_right)) // math.gcd(f(arr_left), f(arr_right))

print(f(nums))