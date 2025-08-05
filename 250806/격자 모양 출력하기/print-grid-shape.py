n, m = map(int, input().split())
nums = [[0] * n for _ in range(n)]

for i in range(m):
    a, b = map(int, input().split())
    nums[a-1][b-1] = a * b

for i in nums:
    print(*i)