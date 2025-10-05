class Distance():
    def __init__(self, distance, number):
        self.distance = distance
        self.number = number

n = int(input())
dots_distance = []

for i in range(1, n + 1):
    x, y = map(int, input().split())
    
    if x < 0:
        x *= -1
    elif y < 0:
        y *= -1

    dots_distance.append(Distance(x + y, i))

result = sorted(dots_distance, key = lambda x:(x.distance, x.number))

for i in result:
    print(i.number)