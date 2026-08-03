N, K, P, T = map(int, input().split())
events = [list(map(int, input().split())) for _ in range(T)]
events.sort()
infected = [1 if i == P else 0 for i in range(N + 1)]
count = [0] * (N + 1)

for i in range(T):
    x, y = events[i][1], events[i][2]
    x_was_infected = infected[x]
    y_was_infected = infected[y]
    
    if x_was_infected == 1 and count[x] < K:
        infected[y] = 1
        count[x] += 1

    if  y_was_infected == 1 and count[y] < K:
        infected[x] = 1
        count[y] += 1

for i in range(1, N + 1):
    print(infected[i], end="")