n = int(input())
words = []

for i in range(n):
    s = input()
    words.append(s)

words.sort()

for i in words:
    print(i)