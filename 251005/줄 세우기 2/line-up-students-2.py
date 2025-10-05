class Info():
    def __init__(self, height, weight, number):
        self.height = height
        self.weight = weight
        self.number = number

n = int(input())
students = []
for i in range(1, n + 1):
    h, w = map(int, input().split())
    students.append(Info(h, w, i))

students.sort(key=lambda x:(x.height, -x.weight))

for i in students:
    print(f"{i.height} {i.weight} {i.number}")