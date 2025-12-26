"""
🔰 6. Maximum Average Subarray I
Description:
Find the maximum average value of a subarray of length k.

Input:

python
Copy
Edit
nums = [1,12,-5,-6,50,3], k = 4
"""



def maximum_array_subarray(nums, k):
    maxi = curr_sum = sum(nums[:k])
    n = len(nums)
    for i in range(k , n):
        curr_sum += nums[i] - nums[i - k]
        maxi = max(maxi, curr_sum)
    return maxi / k
print(maximum_array_subarray([1,12,-5,-6,50,3], 4))