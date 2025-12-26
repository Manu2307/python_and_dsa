#second highest frequency number
#
# ##using Counter
# from collections import Counter
# def second_highest_frequency_number(nums):
#     c1 = Counter(nums)
#     print(c1.most_common()[1][0])
#
# second_highest_frequency_number([1 , 2, 4 , 6, 1, 1, 5, 5,3,6,4])


def second_highest_frequency_num(nums):
    frequency_dict = {}
    for i in nums:
        if i in frequency_dict:
            frequency_dict[i] += 1
        else:
            frequency_dict[i] = 1
    first_max = second_max = float('-inf')
    first_max_key = second_max_key = None
    for key, value in frequency_dict.items():
        if value > first_max:
            second_max = first_max
            second_max_key = first_max_key
            first_max = value
            first_max_key = key
        elif first_max > value > second_max:
            second_max = value
            second_max_key = key
    return second_max_key
print(second_highest_frequency_num([2, 4 , 1, 1,1, 5, 5,3,6]))

