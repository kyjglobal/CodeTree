# Lesson 2. 값을 반환하는 함수

## 7/24

## 학습 개념
1. 값을 반환하는 재귀함수
- 동일한 상황이 반복되는 것을 재귀적으로 찾는 것
- 지극히 당연한 종료조건 정의

2. 각 자리 숫자의 합
def f(n):
    if n < 10:
        return n

    return f(n // 10) + (n % 10)

3. 각 자리 숫자들 중 짝수를 제외한 합
def f(n):
    if n < 10:
        if n % 2 == 0:
            return 0
        else:
            return n

    remainder = n % 10
    if remainder % 2 == 0:
        return f(n // 10)
    else:
        return f(n // 10) + remainder

4. 점화식과 수열의 n번째 원소
def f(n):
    # 종료 조건
    if n == 1:
        return 2
    if n == 2:
        return 7

    # 점화식
    return f(n - 1) + 2 * f(n - 2)

5. 재귀 트리

## 핵심 정리
재귀함수를 이용한 최소공배수 문제

n = int(input())
a = list(map(int, input().split()))

def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)

def lcm(a, b):
    return a * b // gcd(a, b)

def solution(idx):
    if idx == 0:
        return a[0]

    return lcm(solution(idx - 1), a[idx])

print(solution(n - 1))

핵심은 두 수의 최소공배수를 구하는 것을 반복하는 것이다.