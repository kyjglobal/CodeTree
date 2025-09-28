class Info:
    def __init__(self, codename, score):
        self.codename = codename
        self.score = score

agents = []

for _ in range(5):
    codename, score = tuple(input().split())
    score = int(score)
    agents.append(Info(codename, score))

x = min(agents, key=lambda agent: agent.score)

print(x.codename, x.score)