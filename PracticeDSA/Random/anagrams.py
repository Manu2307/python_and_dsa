# Problem 3: Group Anagrams
#
# Description:
# Given an array of strings, group anagrams together.
#
# Sample Input:
#  ["eat","tea","tan","ate","nat","bat"]
# Sample Output:
#  [["eat","tea","ate"],["tan","nat"],["bat"]]


from collections import defaultdict

def group_anagrams(words_list):
    anagrams = defaultdict(list)

    for word in words_list:
        key = ''.join(sorted(word))
        anagrams[key].append(word)

    return list(anagrams.values())

sample_input = ["eat","tea","tan","ate","nat","bat"]
print(group_anagrams(sample_input))
