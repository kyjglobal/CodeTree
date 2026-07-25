# Lesson 2. 값을 반환하는 함수

## 7/23

## 학습 개념
1. 전역 변수 (Global 변수)
함수 밖에서 선언한 값을 함수 내부에서 바로 사용하기

_list = [1, 2, 3, 4]

def sum_all():
    sum_val = 0
    for elem in _list:
        sum_val += elem

    return sum_val

total_sum = sum_all()
print(total_sum)

2. Scope
local 변수: 함수 안에서 정의한 변수는, 함수를 벗어나면 더 이상 쓰일 수 없음.
함수 내에서 global 변수로 인식하게 하려면 global 표식을 해줘야 함.

3. 같은 변수 이름의 사용
같은 변수 이름을 갖는 경우 가장 가까이에 있는 변수를 사용하게 됨


a, b = 10, 20


def modify(a, b):
    print(a, b)
    print_a_and_b()
    a, b = b, a


def print_a_and_b():
    print(a, b)


modify(50, 60)
print_a_and_b()

출력 결과
50 60
10 20 
10 20

## 핵심 정리