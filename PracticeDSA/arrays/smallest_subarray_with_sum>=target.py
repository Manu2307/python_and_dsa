def min_subarray_len(target, nums):
    """
    Return the length of the smallest contiguous subarray
    with sum >= target. Return 0 if none exists.
    """
    # Your code here
    if target <= 0 or not nums:
        return 0
    if nums[0] == target:
        return 1
    start = 0
    current_sum = 0
    min_length = float('inf')

    for end in range(len(nums)):
        current_sum += nums[end]
        while current_sum >= target:
            min_length = min(min_length, end - start + 1)
            current_sum -= nums[start]
            start += 1
    return 0 if min_length == float('inf') else min_length


print(min_subarray_len(7, [2,3,1,2,4,3]))  # Expected 2
print(min_subarray_len(15, [1,2,3,4,5]))   # Expected 5
print(min_subarray_len(11, [1,1,1,1,1,1,1,1]))  # Expected 0
