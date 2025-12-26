def palindrome_check(num):
    temp = num
    reversed_number = 0
    while num > 0:
        digit = num % 10
        reversed_number = reversed_number * 10 + digit
        num = num // 10
    print(reversed_number)
    return reversed_number == temp
print(palindrome_check(121))
