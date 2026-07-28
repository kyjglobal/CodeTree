class Nums():
    def __init__(self, num, sequence):
        self.num = num
        self.sequence = sequence

n = int(input())
nums = list(map(int, input().split()))
cnums = []

for seq, num in enumerate(nums, start = 1):
    cnums.append(Nums(num, seq))

sorted_cnums = sorted(cnums, key=lambda x: (x.num, x.sequence))

for i in range(n):
    for j in range(n):
        if cnums[i].num == sorted_cnums[j].num and cnums[i].sequence == sorted_cnums[j].sequence:
            print(j + 1, end=" ")
