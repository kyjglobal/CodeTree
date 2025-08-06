n = int(input())
str1 = list(input().split())

tot_str = "".join(str1)

for i in range(0, len(tot_str), 5):
    x = tot_str[i:i+5]
    print(x)