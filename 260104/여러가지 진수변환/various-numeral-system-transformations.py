N, B = map(int, input().split())

def quaternary(n, b):
    digits = []

    while True:
        if n < b:
            digits.append(n)
            break

        digits.append(n % b)
        n //= b

    result = "".join(map(str, digits[::-1]))
    return result

print(quaternary(N, B))