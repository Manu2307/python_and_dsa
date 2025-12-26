def remove_duplicates(nums):
    """
    Remove duplicates in-place from a sorted array.
    Return the number of unique elements.
    """
    if not nums:
        return 0
    slow = 0
    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]
    return slow + 1


# Sample Tests
nums1 = [1, 1, 2]
k1 = remove_duplicates(nums1)
print(k1, nums1[:k1])  # Expected 2 [1, 2]

nums2 = [0,0,1,1,1,2,2,3,3,4]
k2 = remove_duplicates(nums2)
print(k2, nums2[:k2])  # Expected 5 [0, 1, 2, 3, 4]
