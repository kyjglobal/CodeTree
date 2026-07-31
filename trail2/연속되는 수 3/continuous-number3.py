n = int(input())
nums = [1 if int(input()) > 0 else -1 for _ in range(n)]
max_cnt = 0
cnt = 1

for i in range(n - 1):
    if nums[i] == nums[i + 1]:
        cnt += 1
    else:
        max_cnt = max(max_cnt, cnt)
        cnt = 1
    
max_cnt = max(max_cnt, cnt)
print(max_cnt)