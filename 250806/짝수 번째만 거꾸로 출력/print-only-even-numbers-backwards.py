s = input()

if len(s) % 2 == 0:
    print(s[-1::-2])
else:
    print(s[-2::-2])