# Lesson 2. 값을 반환하는 함수

## 7/21 ~ 7/22

## 학습 개념 및 정리
1. Swap 함수
Swap 함수를 통한 immutable과 mutable한 변수
immutable - tuple, string, int, bool
mutable - list, dict

immutable한 변수는 변수가 갖고 있던 값을 복사하여 넘겨주고,
mutable한 변수가 드대로 넘어가는 성질이 있다.

2. 리스트를 인자로 받는 함수
list는 mutable한 변수임.
mutable한 변수를 함수 인자로 넘기게 되면 해당 변수 자체의 주소가 넘어감
0 -> 해당 인자에 주는 모든 변화가 고스란히 함수 호출시 넘겼던 변수에 남게 됨

3. 문자열을 인자로 받는 함수
string은 immutable하기 때문에 함수 인자로 넘기게 되면 변수 자체가 넘어가지 않고,
항상 값을 복사하여 넘어감.