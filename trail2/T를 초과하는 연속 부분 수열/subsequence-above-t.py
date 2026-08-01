n, t = map(int, input().split())
nums = list(map(int, input().split()))
max_cnt = 0
cnt = 0

for i in range(n):
    if nums[i] > t:
        cnt += 1
    else:
        max_cnt = max(max_cnt, cnt)
        cnt = 0

max_cnt = max(max_cnt, cnt)
print(max_cnt)