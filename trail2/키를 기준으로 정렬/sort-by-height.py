class Student():
    def __init__(self, name, height, weight):
        self.name = name
        self.height = height
        self.weight = weight

n = int(input())
students = []

for i in range(n):
    name, height, weight = input().split()
    students.append(Student(name, int(height), int(weight)))

students.sort(key=lambda x: x.height)

for i in range(n):
    x = students[i]
    print(x.name, x.height, x.weight)