n = int(input())

def binary_number(x):
    digits = []

    while True:
        if x < 2:
            digits.append(x)
            break

        digits.append(x % 2)
        x //= 2

    result= "".join(map(str, digits[::-1]))
    return result

print(binary_number(n))