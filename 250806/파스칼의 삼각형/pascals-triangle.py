n = int(input())
nums = [[0] * n for _ in range(n)]
x = [[1] for _ in range(n)]

for i in range(n):
    nums[i][0] = 1

for i in range(1, n):
    for j in range(1, i + 1):
        nums[i][j] = nums[i - 1][j - 1] + nums[i - 1][j]
        x[i].append(nums[i][j])

for i in x:
    print(*i)