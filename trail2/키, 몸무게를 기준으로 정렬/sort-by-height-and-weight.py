class Info():
    def __init__(self, name, height, weight):
        self.name = name
        self.height = height
        self.weight = weight

n = int(input())
infos = []

for i in range(n):
    name, h, w = input().split()
    infos.append(Info(name, int(h), int(w)))

infos.sort(key=lambda x: (x.height, -x.weight))

for i in range(n):
    x = infos[i]
    print(x.name, x.height, x.weight)