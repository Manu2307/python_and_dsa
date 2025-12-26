"""
Given an array of positive integers nums and a positive integer target,
return the minimal length of a contiguous subarray of which the sum
is greater than or equal to target.
If there is no such subarray, return 0 instead.
nums = [2, 3, 1, 2, 4, 3]
target = 7
Output:
2
Explanation: Subarray [4, 3] is the shortest with sum ≥ 7.


"""
def min_subarray_len_brute(nums, target):
    n = len(nums)
    min_len = float('inf')
    for i in range(n):
        sum = 0
        for j in range(i , n):
            sum += nums[j]
            if sum >= target:
                min_len = min(min_len, j - i + 1)
    return min_len
print(min_subarray_len_brute([2, 1, 5, 2, 3, 2], 7))


# def optimal(nums, target):
#     n = len(nums)
#     total = 0
#     left = 0
#     min_len = float('inf')
#     for right in range(n):
#         total += nums[right]
#         while total >= target:
#             min_len = min(min_len, right - left + 1)
#             total -= nums[left]
#             left += 1
#     return min_len
#
#
# print(optimal([2, 3, 1, 2, 4, 3], 7))

