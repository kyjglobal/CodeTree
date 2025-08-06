a, b = input().split()
max_num = max(ord(a), ord(b))
min_num = min(ord(a), ord(b))

print(max_num + min_num, max_num - min_num)