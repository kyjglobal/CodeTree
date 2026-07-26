class Profile():
    def __init__(self, id, level):
        self.id = id
        self.level = level

id, level = input().split()
profile1 = Profile("codetree", 10)
profile2 = Profile(id, level)

print(f"user {profile1.id} lv {profile1.level}")
print(f"user {profile2.id} lv {profile2.level}")