def reverse_array(nums):
    """
    Reverse the array in-place using two pointers.
    """
    left = 0
    right = len(nums) - 1

    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1

# Sample Tests
nums1 = [1, 2, 3, 4, 5]
reverse_array(nums1)
print(nums1)  # Expected [5, 4, 3, 2, 1]

nums2 = [10, 20, 30]
reverse_array(nums2)
print(nums2)  # Expected [30, 20, 10]
