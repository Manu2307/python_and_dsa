"""
383. Ransom Note

Given two strings ransomNote and magazine, return true if ransomNote can be constructed by using the letters from magazine and false otherwise.

Each letter in magazine can only be used once in ransomNote.



Example 1:

Input: ransomNote = "a", magazine = "b"
Output: false
Example 2:

Input: ransomNote = "aa", magazine = "ab"
Output: false
Example 3:

Input: ransomNote = "aa", magazine = "aab"
Output: true
"""


def ransomNote(ransomNote, magazine):
    magazine_dict = {}
    for i in magazine:
        if i in magazine_dict:
            magazine_dict[i] += 1
        else:
            magazine_dict[i] = 1
    for i in ransomNote:
        if i not in magazine_dict or ransomNote.count(i) > magazine_dict[i]:
            return False
    return True
print(ransomNote("baa", "aab"))