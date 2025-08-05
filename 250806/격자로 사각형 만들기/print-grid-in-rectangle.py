n = int(input())
nums = [[1] * n for _ in range(n)]

for i in range(1, n):
    for j in range(1, n):
        nums[i][j] = nums[i - 1][j - 1] + nums[i - 1][j] + nums[i][j - 1]

for i in nums:
    print(*i)