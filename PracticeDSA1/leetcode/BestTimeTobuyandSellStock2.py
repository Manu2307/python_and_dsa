"""
128. Longest Consecutive Sequence
Solved
Medium
Topics
premium lock icon
Companies
Given an unsorted array of integers nums, return the length of the longest consecutive elements sequence.

You must write an algorithm that runs in O(n) time.



Example 1:

Input: nums = [100,4,200,1,3,2]
Output: 4
Explanation: The longest consecutive elements sequence is [1, 2, 3, 4]. Therefore its length is 4.
Example 2:

Input: nums = [0,3,7,2,5,8,4,6,0,1]
Output: 9
Example 3:
Input: nums = [1,0,1,2]
Output: 3
"""

from collections import deque
def long_consecutive_sequence(nums):
    nums = set(nums)
    visited = set()
    max_length = 0
    for num in nums:
        if num not in visited:
            visited.add(num)
            queue = deque()
            queue.append(num)
            current_length = 1
            while queue:
                current_ele = queue.popleft()
                prev_ele = current_ele - 1
                next_ele = current_ele + 1
                if prev_ele in nums and prev_ele not in visited:
                    visited.add(prev_ele)
                    queue.append(prev_ele)
                    current_length += 1
                if next_ele in nums and next_ele not in visited:
                    visited.add(next_ele)
                    queue.append(next_ele)
                    current_length += 1
            max_length = max(max_length, current_length)
    return max_length
print(long_consecutive_sequence([0,3,7,2,5,8,4,6,0,1]))



