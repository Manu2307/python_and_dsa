def move_zeros(nums):
    """
    Move all zeros in the list to the end while maintaining
    the order of non-zero elements. Modify the list in-place.
    """
    if not nums:
        return None
    slow = 0
    for fast in range(len(nums)):
        if nums[fast] != 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1


# Sample Tests
nums1 = [0, 1, 0, 3, 12]
move_zeros(nums1)
print(nums1)  # Expected [1, 3, 12, 0, 0]

nums2 = [0, 0, 1]
move_zeros(nums2)
print(nums2)  # Expected [1, 0, 0]

nums3 = [4, 2, 4, 0, 0, 3, 0, 5, 1, 0]
move_zeros(nums3)
print(nums3)  # Expected [4, 2, 4, 3, 5, 1, 0, 0, 0, 0]
