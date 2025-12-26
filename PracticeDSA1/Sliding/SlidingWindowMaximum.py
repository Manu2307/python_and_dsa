"""🔰 4. Sliding Window Maximum
Description:
Find the maximum in every subarray of size k.

Input:

python
Copy
Edit
nums = [1,3,-1,-3,5,3,6,7], k = 3
Output:

csharp
Copy
Edit
[3,3,5,5,6,7]
Explanation:
Maximums of each sliding window."""


def sliding_window_maximum(nums, k):
    n = len(nums)
    result = []
    for i in range(n - k + 1):
        max = float('-inf')
        for j in range(i, i + k):
            if nums[j] >= max:
                max = nums[j]
        result.append(max)
    return result
print(sliding_window_maximum( [1,3,-1,-3,5,3,6,7], 3))


def sliding_window_maximum2(nums , k):
    result = []
    n = len(nums)
    for i in range(n - k + 1):
        result.append(max(nums[i:i+k]))
    return result
print(sliding_window_maximum2([1,3,-1,-3,5,3,6,7], 3))



