"""
Input: nums1 = [1,2,2,1], nums2 = [2,2]
Output: [2,2]
Input: nums1 = [4,9,5], nums2 = [9,4,9,8,4]
Output: [4,9]
Input: nums1 = [1,1,1,2], nums2 = [1,1]
Output: [1,1]
Input: nums1 = [3,1,2], nums2 = [1,1]
Output: [1]

"""


from collections import Counter
def intersectionOfTwoArrays(arr1, arr2):
    result = []
    c1, c2 = Counter(arr1), Counter(arr2)
    for i in c1:
        if i in c2:
            result.extend(min(c1[i], c2[i]) * [i])
    return result
print(intersectionOfTwoArrays([4,9,5], [9,4,9,8,4]))