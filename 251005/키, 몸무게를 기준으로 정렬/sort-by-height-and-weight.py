class Info():
    def __init__(self, n, h, w):
        self.n = n
        self.h = h
        self.w = w

x = int(input())
students = []

for _ in range(x):
    n, h, w = input().split()
    students.append(Info(n, int(h), int(w)))

students.sort(key=lambda x:(x.h, -x.w))

for i in students:
    print(f"{i.n} {i.h} {i.w}")