A = input()

def is_palindrome(s):
    for i in range(len(s)):
        if s[i] != s[len(s) - i - 1]:
            return False
    return True

if is_palindrome(A):
    print('Yes')
else:
    print('No')
    