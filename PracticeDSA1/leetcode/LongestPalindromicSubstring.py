"""
5. Longest Palindromic Substring
Solved
Medium
Topics
premium lock icon
Companies
Hint
Given a string s, return the longest palindromic substring in s.



Example 1:

Input: s = "babad"
Output: "bab"
Explanation: "aba" is also a valid answer.
Example 2:

Input: s = "cbbd"
Output: "bb"
"""

# #bruteforce - o(n**3)
# def LongestPalindromicSubstring(s):
#     n = len(s)
#     max_len_pal = ""
#     for i in range(n):
#         for j in range(i + 1, n):
#             pal = s[i:j]
#             if pal == pal[::-1]:
#                 if len(pal) > len(max_len_pal):
#                     max_len_pal = pal
#     return max_len_pal
# print(LongestPalindromicSubstring("babad"))



#

def optimal(s):
    left = 0
    max_len_pal = ""
    right = 0
    n = len(s)
    current_str = ""
    for i in range(n):
        current_str += s[right]
        while current_str == current_str[::-1]:
            right += 1
            if len(current_str) > max_len_pal:
                max_len_pal = current_str


print(optimal('babad'))





