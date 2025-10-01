class Info():
    def __init__(self, name, kor, eng, math):
        self.name = name
        self.kor = kor
        self.eng = eng
        self.math = math

n = int(input())
students = []

for _ in range(n):
    a, b, c, d = input().split()
    students.append(Info(a, int(b), int(c), int(d)))

result = sorted(students, key=lambda x: (-x.kor, -x.eng, -x.math))

for i in result:
    print(i.name, i.kor, i.eng, i.math)