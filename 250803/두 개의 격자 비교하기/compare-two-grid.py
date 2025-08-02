n, m = map(int, input().split())
nums1 = [list(map(int, input().split())) for _ in range(n)]
nums2 = [list(map(int, input().split())) for _ in range(n)]
crt = [[1] * n for _ in range(m)]

for i in range(n):
    for j in range(m):
        if nums1[i][j] == nums2[i][j]:
            crt[i][j] = 0

for i in range(n):
    for j in range(m):
        print(crt[i][j], end=" ")
    print()
