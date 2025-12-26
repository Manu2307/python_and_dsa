def CountremoveElement(nums, ele):
    k = 0
    for i in range(len(nums)):
        if nums[i] != ele:
            nums[k] = nums[i]
            k += 1
    return k
print(CountremoveElement([3,2,2,3], 3))

