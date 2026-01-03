N = input()

def binary_to_numbers(n):
    numbers = []
    result = 0

    for i in reversed(str(n)):
        numbers.append(int(i))

    for i in range(len(numbers)):
        result += numbers[i] * (2 ** i)

    return result * 17

def numbers_to_binary(n):
    result = []

    while True:
        if n < 2:
            result.append(n)
            break

        result.append(n % 2)
        n //= 2

    return "".join(map(str, result[::-1]))

n = binary_to_numbers(N)
print(numbers_to_binary(n))