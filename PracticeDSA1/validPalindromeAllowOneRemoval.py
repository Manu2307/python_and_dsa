#🟩 9. Valid Palindrome II (Allow one removal)


def is_valid_palindrome(str1):
    for i in range(len(str1)):
        str2 = str1[:i] + str1[i + 1 :]
        if str2 == str2[::-1]:
            return True
    return False
print(is_valid_palindrome("amai"))


#say you have some o(n**2) problem and you wanna do it with o(n) then
#think about two pointer approach


    
