class Info:
    def __init__(self, n, order):
        self.n = n
        self.order = order

n = int(input())
nums = list(map(int, input().split()))
new_nums = []

for i in range(n):
    new_nums.append(Info(nums[i], i))

new_nums.sort(key=lambda x:(x.n, x.order))

x = [0] * n
for i, k in enumerate(new_nums):
    index = k.order
    x[index] = i + 1

print(*x)