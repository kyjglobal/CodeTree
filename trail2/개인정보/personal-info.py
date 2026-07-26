class Info():
    def __init__(self, name, height, weight):
        self.name = name
        self.height = height
        self.weight = weight

infos = []
for i in range(5):
    name, height, weight = input().split()
    infos.append(Info(name, int(height), float(weight)))

infos.sort(key=lambda x: x.name)

print("name")
for i in range(5):
    x = infos[i]
    print(x.name, x.height, x.weight)

print()

infos.sort(key=lambda x: -x.height)

print("height")
for i in range(5):
    x = infos[i]
    print(x.name, x.height, x.weight)