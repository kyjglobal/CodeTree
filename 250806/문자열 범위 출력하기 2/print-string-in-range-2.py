s = input()
x = int(input())

if x > len(s):
    print(s[::-1])
else:
    print(s[-x:][::-1])