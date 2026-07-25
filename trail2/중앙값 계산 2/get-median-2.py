n = int(input())
nums = list(map(int, input().split()))
sorted_nums = []

for i in range(n):
    sorted_nums.append(nums[i])
    sorted_nums.sort()

    if i % 2 == 0:
        print(sorted_nums[i // 2], end=" ")