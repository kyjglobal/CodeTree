class Info():
    def __init__(self, name, addr, city):
        self.name = name
        self.addr = addr
        self.city = city

n = int(input())
infos = []

for i in range(n):
    name, addr, city = input().split()
    infos.append(Info(name, addr, city))

max_idx = 0

for i in range(1, n):
    if infos[max_idx].name < infos[i].name:
        max_idx = i

print(f"name {infos[max_idx].name}")
print(f"addr {infos[max_idx].addr}")
print(f"city {infos[max_idx].city}")