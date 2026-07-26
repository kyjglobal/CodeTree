class Profile():
    def __init__(self, code_name, score):
        self.code_name = code_name
        self.score = score

profiles = []

for i in range(5):
    c, s = input().split()
    profiles.append(Profile(c, int(s)))

min_idx = 0
for i in range(1, 5):
    if profiles[min_idx].score > profiles[i].score:
        min_idx = i

print(profiles[min_idx].code_name, profiles[min_idx].score)