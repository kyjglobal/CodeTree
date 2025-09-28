class Secret:
    def __init__(self, secret_code, meeting_point, time):
        self.secret_code = secret_code
        self.meeting_point = meeting_point
        self.time = time

a, b, c = input().split()
x = Secret(a, b, c)

print(f"secret code : {x.secret_code}")
print(f"meeting point : {x.meeting_point}")
print(f"time : {x.time}")