n, k, t = input().split()
n, k = int(n), int(k)
words = []

def solution():
    if len(s) >= len(t):
        for i in range(len(t)):
            if s[i] != t[i]:
                return False
        return True
    else:
        return False

for i in range(n):
    s = input()

    if solution():
        words.append(s)

words.sort()
print(words[k - 1])