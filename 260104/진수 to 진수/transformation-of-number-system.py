a, b = map(int, input().split())
n = input()

def solution(a, b, n):
    numbers = []
    x = 0
    result = []


    for i in reversed(n):
        numbers.append(int(i))

    for i in range(len(numbers)):
        x += numbers[i] * (a ** i)

    while True:
        if x < b:
            result.append(x)
            break

        result.append(x % b)
        x //= b

    return "".join(map(str, result[::-1]))

print(solution(a, b, n))