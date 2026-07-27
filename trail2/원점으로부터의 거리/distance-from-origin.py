class Distance():
    def __init__(self, dis, num):
        self.dis = dis
        self.num = num

def get_dis(x, y):
    return abs(x) + abs(y)

n = int(input())
distances = []

for i in range(n):
    a, b = map(int, input().split())
    distances.append(Distance(get_dis(a, b), i + 1))

distances.sort(key=lambda x: x.dis)

for i in distances:
    print(i.num)