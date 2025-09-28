class Info():
    def __init__(self, name, address, local):
        self.name = name
        self.address = address
        self.local = local

n = int(input())

info = []

for i in range(n):
    name, address, local = input().split()
    info.append(Info(name, address, local))
    
result = max(info, key=lambda x: x.name)

print(f"name {result.name}")
print(f"addr {result.address}")
print(f"city {result.local}")