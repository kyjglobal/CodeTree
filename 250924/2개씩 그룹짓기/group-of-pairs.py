n = int(input())
nums = list(map(int, input().split()))

nums.sort()

sum_nums = []

for i in range(n):
    sum_nums.append(nums[i] + nums[-1 -i])

print(max(sum_nums))