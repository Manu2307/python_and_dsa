def findMedianSortedArrays(nums1, nums2):
    m, n = len(nums1), len(nums2)
    total = m + n

    i = j = 0
    prev = curr = 0

    for _ in range(total // 2 + 1):
        prev = curr

        if i < m and (j >= n or nums1[i] <= nums2[j]):
            print(nums1[i], nums2[j] if j < n else 'inf')
            curr = nums1[i]
            i += 1
        else:
            curr = nums2[j]
            j += 1

    # If total length is even, median is average of two middle values
    if total % 2 == 0:
        return (prev + curr) / 2

    # If total length is odd, median is middle value
    return curr


nums1 = [1, 3, 6, 8, 10, 12, 50]
nums2 = [2, 4, 5]

print(findMedianSortedArrays(nums1, nums2))

















# nums1 = [1, 2]
# nums2 = [3, 4]