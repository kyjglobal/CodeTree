n = int(input())
nums1 = list(map(int, input().split()))
nums2 = list(map(int, input().split()))

nums1.sort()
nums2.sort()

equal = True

for i in range(n):
    if nums1[i] != nums2[i]:
        equal = False

if equal:
    print('Yes')
else:
    print('No')