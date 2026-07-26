class Solution():
    def __init__(self, code, color, second):
        self.code = code
        self.color = color
        self.second = second

code, color, second = input().split()
solution = Solution(code, color, second)

print(f"code : {solution.code}")
print(f"color : {solution.color}")
print(f"second : {solution.second}")