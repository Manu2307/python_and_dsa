def two_sum_not_sorted(nums, target):
    dict1 = {}
    for i, num in enumerate(nums):
        difference = target - num
        if difference in dict1:
            return [dict1[difference], i]
        else:
            dict1[num] = i
print(two_sum_not_sorted([1, 2 ,4 , 9, 5, 7], 12))

