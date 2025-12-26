def is_palindrome(str1):
    left , right = 0, len(str1) - 1
    while left <= right:
        if str1[left] == str1[right]:
            left += 1
            right -= 1
        else:
            return False
    return True
print(is_palindrome("mami"))
