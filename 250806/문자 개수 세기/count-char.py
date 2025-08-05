s = input()
a = input()
cnt = 0

for i in range(len(s)):
    if s[i] == a:
        cnt += 1

print(cnt) 