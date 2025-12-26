"""
 2. Longest Substring Without Repeating Characters
Problem: Given a string s, find the length of the longest substring without repeating characters.

Input: "abcabcbb"

Output: 3

Explanation: "abc" is the longest without repetition.
"""
def lengthOfLongestSubstring(s: str) -> int:
    left = 0
    right = 0
    n = len(s)
    nl = []
    maximum = 0
    while right < n:
        if s[right] not in nl:
            nl.append(s[right])
            right += 1
            maximum = max(maximum, right - left)
        else:
            nl.remove(s[left])
            left += 1
    return maximum
print(lengthOfLongestSubstring("manikantagandepalli"))