class Info:
    def __init__(self, name, height, weight):
        self.name = name
        self.height = height
        self.weight = weight

students = []

for _ in range(5):
    n, h, w = input().split()
    students.append(Info(n, int(h), float(w)))
    
result_name = sorted(students, key=lambda x:x.name)
result_height = sorted(students, key=lambda x:-x.height)

print("name")
for i in result_name:
    print(f"{i.name} {i.height} {i.weight}")

print()

print("height")
for i in result_height:
    print(f"{i.name} {i.height} {i.weight}")