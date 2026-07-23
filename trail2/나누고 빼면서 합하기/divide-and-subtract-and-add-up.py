n, m = map(int, input().split())
a = [0] + list(map(int, input().split()))

def solution():
    total_sum = 0
    global m

    while m:
        total_sum += a[m]

        if m % 2 != 0:
            m -= 1
        else:
            m //= 2

    return total_sum

print(solution())