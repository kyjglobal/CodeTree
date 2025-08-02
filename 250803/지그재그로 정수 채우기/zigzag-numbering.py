n, m = map(int, input().split())
nums = [[0] * m for _ in  range(n)]

for i in range(m):
    x = i * n
    if i % 2 == 0:
        for j in range(n):
            nums[j][i] = x + j
    else:
        for j in range(n):
            nums[j][i] = x + (n - 1 - j)

for i in nums:
    print(*i)