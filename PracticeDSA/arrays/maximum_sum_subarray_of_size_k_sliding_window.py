def max_sum_subarray(nums, k):
    """
    Return the maximum sum of any contiguous subarray of size k.
    """
    if not nums or k <= 0 or  k > len(nums):
        return 0

    window_sum = sum(nums[:k])
    max_sum = window_sum
    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i-k]
        max_sum = max(max_sum, window_sum)

    return max_sum


# Sample Tests
print(max_sum_subarray([2, 1, 5, 1, 3, 2], 3))  # Expected 9
print(max_sum_subarray([2, 3, 4, 1, 5], 2))    # Expected 7
