def two_sum(nums, target):
    """
    Given a list of integers `nums` and an integer `target`,
    return indices of the two numbers such that they add up to target.
    """
    mapping = {}
    for i, num in enumerate(nums):
        if target - num in mapping:
            return [mapping[target-num], i]
        mapping[num] = i

# Sample Tests
print(two_sum([2,7,11,15], 9))   # Expected [0, 1]
print(two_sum([3,2,4], 6))       # Expected [1, 2]
print(two_sum([3,3], 6))         # Expected [0, 1]
