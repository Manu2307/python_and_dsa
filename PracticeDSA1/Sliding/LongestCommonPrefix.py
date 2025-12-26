"""
Write a function to find the longest common prefix string amongst an array of strings.
If there is no common prefix, return an empty string "".
Example 1:
Input: strs = ["flower","flow","flight"]
Output: "fl"
Example 2:
Input: strs = ["dog","racecar","car"]
Output: ""
Explanation: There is no common prefix among the input strings.
"""

def longest_common_prefix(s):
    first_one = s[0]
    n = len(s)
    for i in range(1, n):
        while not s[i].startswith(first_one):
            first_one = first_one[:-1]
            if not first_one:
                return ""
    return first_one
print(longest_common_prefix(["flower","flow","flight"]))


