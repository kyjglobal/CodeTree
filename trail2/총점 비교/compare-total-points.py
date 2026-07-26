class Student():
    def __init__(self, name, a, b, c):
        self.name = name
        self.a = a
        self.b = b
        self.c = c

n = int(input())
students = []

for i in range(n):
    name, a, b, c = input().split()
    students.append(Student(name, int(a), int(b), int(c)))

students.sort(key=lambda x: x.a + x.b + x.c)

for i in range(n):
    x = students[i]
    print(x.name, x.a, x.b, x.c)