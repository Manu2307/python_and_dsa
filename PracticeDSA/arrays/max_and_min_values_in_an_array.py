def find_min_max(nums):
    """
    Given a list of integers, return a tuple (min_value, max_value).
    """
    if not nums:
        return None, None
    min_value = max_value = nums[0]

    for num in nums[1:]:
        if num < min_value:
            min_value = num
        if num > max_value:
            max_value = num
    return min_value, max_value


# Sample Tests
print(find_min_max([3, 1, 9, 7, 5]))   # Expected (1, 9)
print(find_min_max([10, 10, 10]))      # Expected (10, 10)
