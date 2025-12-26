# #without using two pointer approach
# #o(n**3)
# def find_triplets(nums, val):
#     result = set()
#     for i in range(len(nums)):
#         for j in range(i + 1, len(nums)):
#             for k in range(j + 1, len(nums)):
#                 if nums[i] + nums[j] + nums[k] == val:
#                     result.add((nums[i], nums[j], nums[k]))
#     return list(result)
# print(find_triplets([1, 3, 5, 6, 3, 5, 0],9 ))


# ##Efficient way using two pointer approach
#
# def find3Sum(nums, val):
#     nums.sort()
#     result = []
#     n = len(nums)
#     for i in range(n):
#         if i > 0 and nums[i - 1] == nums[i]:
#             continue
#         left, right = i + 1, n - 1
#         while left < right:
#             triplet_sum = nums[i] + nums[left] + nums[right]
#             if triplet_sum == val:
#                 result.append([nums[i], nums[left], nums[right]])
#                 while left < right and nums[left + 1] == nums[left]:
#                     left += 1
#                 while left < right and nums[right - 1] == nums[right]:
#                     right -= 1
#                 left += 1
#                 right -= 1
#             elif triplet_sum < val:
#                 left += 1
#             else:
#                 right -= 1
#     return result
# print(find3Sum([-1,0,1,2,-1,-4], 0))



###4sum
def foursum(nums, val):
    n = len(nums)
    result = []
    nums.sort()
    for i in range(len(nums)):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        for j in range(i + 1, len(nums)):
            if j > i + 1 and nums[j] == nums[j - 1]:
                continue
            left , right = j + 1, n - 1
            while left < right:
                sum_4 = nums[i] + nums[j] + nums[left] + nums[right]
                if sum_4 == val:
                    result.append([nums[i], nums[j], nums[left], nums[right]])
                    while left < right and nums[left + 1] == nums[left]:
                        left += 1
                    while left < right and nums[right - 1] == nums[right]:
                        right -= 1
                    left += 1
                    right -= 1
                elif sum_4 < 0:
                    left += 1
                else:
                    right -= 1

    return result
print(foursum([1, 0, -1, 0, -2, 2], 0))



