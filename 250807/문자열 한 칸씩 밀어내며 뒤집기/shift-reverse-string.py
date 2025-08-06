s, q = input().split()

for _ in range(int(q)):
    x = int(input())

    if x == 1:
        s = s[1:] + s[0]
        print(s)
    
    elif x == 2:
        s = s[-1] + s[:-1]
        print(s)

    else:
        s = s[::-1]
        print(s)