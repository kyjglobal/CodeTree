class x:
    def __init__(self, code, color, second):
        self.code = code
        self.color = color
        self.second = second

a, b, c = input().split()
RGB1 = x(a, b, int(c))

print(f"code : {RGB1.code}")
print(f"color : {RGB1.color}")
print(f"second : {RGB1.second}")