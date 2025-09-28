class x:
    def __init__(self, id = 'codetree', level = 10):
        self.id = id
        self.level = level

a = x()

n, m = input().split()

b = x(n, m)

print(f"user {a.id} lv {a.level}")
print(f"user {b.id} lv {b.level}")