#🟩 15. Maximum Product of Two Elements in an Array

#one way is sort it and then  take the product of the last two numbers
#And another approach is u find the max two numbers and then product them
#Let's go with the second approach


def find_max_product_of_two_numbers(nums):
    first_max = second_max = float('-inf')
    for i in nums:
        if i > first_max:
            second_max = first_max
            first_max = i
        elif first_max > i > second_max:
            second_max = i
    return first_max * second_max
print(find_max_product_of_two_numbers([2, 6,3,5,2,7, 5]))