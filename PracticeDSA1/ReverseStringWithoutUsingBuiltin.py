#reverse string without using builtin


def reverseStr(str1):
    str1 = list(str1)
    left, right = 0,  len(str1) - 1
    while left < right:
        str1[left], str1[right] = str1[right], str1[left]
        left += 1
        right -= 1
    return str1

print(reverseStr("mani"))
