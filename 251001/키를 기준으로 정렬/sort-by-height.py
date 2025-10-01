class Info():
    def __init__(self, name, height, weight):
        self.name = name
        self.height = height
        self.weight = weight

n = int(input())

students = []

for _ in range(n):
    a, b, c = input().split()
    students.append(Info(a, int(b), int(c)))

result = sorted(students, key=lambda x:x.height)

for i in result:
    print(i.name, i.height, i.weight)