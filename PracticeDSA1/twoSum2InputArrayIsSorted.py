#numbers = [2,5, 6, 7, 11,15], target = 9


def twoSum(nums, target):
    left , right = 0, len(nums) -1
    while left <=right:
        if nums[left] + nums[right] == target:
            return left, right
        elif nums[left] + nums[right] < target:
            left += 1
        else:
            right -= 1
print(twoSum([2,5, 6, 7, 11,15], 9))

