binary = input()

def binary_to_num(s):
    numbers = []
    result = 0

    for i in reversed(s):
        numbers.append(int(i))

    for i in range(len(numbers)):
        result += numbers[i] * (2 ** i)

    return result

print(binary_to_num(binary))        