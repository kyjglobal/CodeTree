def solution(n):
    segments =[0] * 201
    current_pos = 100
    answer = 0

    for _ in range(n):
        line = input().split()
        dist = int(line[0])
        direction = line[1]

        if direction == "R":
            for i in range(current_pos, current_pos + dist):
                segments[i] += 1

            current_pos += dist
        
        else:
            start = current_pos - dist
            for i in range(start, current_pos):
                segments[i] += 1
            
            current_pos -= dist
    
    for i in segments:
        if i > 1:
            answer += 1

    return answer

n = int(input())
print(solution(n))