# def max_sum_subarray_brute(nums, k):
#     n = len(nums)
#     maximum = float('-inf')
#     for i in range(n - k + 1):
#         sum = 0
#         for j in range(i, i + k):
#             sum += nums[j]
#         maximum = max(maximum, sum)
#     return maximum
# print(max_sum_subarray_brute([1, 2, 3, 4, 5], 3))



##sliding window Approach


"""✅ 1. Max Sum Subarray of Size K
Problem: Given an array of integers and a number k, find the maximum sum of any contiguous subarray of size k.

Input: arr = [2, 1, 5, 1, 3, 2], k = 3

Output: 9

Explanation: Subarray [5,1,3] gives max sum."""

def max_sum_subarray(nums, k):
    n = len(nums)
    max_sum = curr_sum = sum(nums[:k])
    for i in range(k, n):
        curr_sum += nums[i] - nums[i - k]
        max_sum = max(max_sum, curr_sum)
    return max_sum
print(max_sum_subarray([1, 3, 9, 6, 6], 3))