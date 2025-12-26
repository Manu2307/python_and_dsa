"""
5. Longest Palindromic Substring

Given a string s, return the longest palindromic substring in s.



Example 1:

Input: s = "babad"
Output: "bab"
Explanation: "aba" is also a valid answer.
Example 2:

Input: s = "cbbd"
Output: "bb"


Constraints:

1 <= s.length <= 1000
s consist of only digits and English letters.
"""


def longestPalindromicSubStr(s):
    n = len(s)
    max_pal = ""
    for i in range(n):
        for j in range(i + 1, n + 1):
            substr = s[i : j]
            if substr == substr[::-1]:
                if len(substr) > len(max_pal):
                    max_pal = substr
    return max_pal
print(longestPalindromicSubStr("babad"))