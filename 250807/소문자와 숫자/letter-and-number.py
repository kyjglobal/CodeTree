s = input()

for i in s:
    if i.isalpha():
        print(i.lower(), end="")
    elif i.isdigit():
        print(i, end="")
