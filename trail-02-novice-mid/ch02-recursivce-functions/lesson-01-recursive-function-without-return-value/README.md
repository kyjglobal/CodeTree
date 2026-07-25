# Lesson 2. 값을 반환하는 함수

## 7/23

## 학습 개념
1. 재귀함수
정의된 함수 f가 해당 함수를 구현하는 데 동일한 함수 f를 다시 이용하게 되는 것
종료조건이 반드시 필요함.

2. 재귀함수에서 print 위치의 중요성
def print_star(n):    # 1부터 n번째 줄까지 별을 출력하는 함수
    if n == 0:        # 종료 조건
        return

    print("*" * n)    # n번째 줄에는 n개의 별을 출력합니다.
    print_star(n - 1) # 1부터 n - 1번째 줄까지 출력하는 함수

-- 실행 결과 --
print_star(3)

>> ***
   **
   *


def print_star(n):  
    if n == 0:      
        return

    print("*" * n)
    print_star(n - 1)
    print("*" * n)

-- 실행 결과 --
print_star(3)

>> ***
   **
   *

def print_star(n):  
    if n == 0:      
        return

    print("*" * n)
    print_star(n - 1)
    print("*" * n)

-- 실행 결과 --
print_star(3)

>> ***
   **
   *
   *
   **
   ***

## 핵심 정리