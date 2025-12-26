def length_of_longest_substring(s):
    """
    Return the length of the longest substring
    without repeating characters.
    """
    # Your code here
    # start = 0
    # maximum = 0
    # seen = set()
    #
    # for end in range(len(s)):
    #     while s[end] in seen:
    #         seen.remove(s[start])
    #         start += 1
    #     seen.add(s[end])
    #     maximum = max(maximum, len(seen))
    # return maximum

    start = 0
    seen = set()

    for end in range(len(s)):
        while s[end] in seen:
            seen.remove(s[start])
            start += 1
        seen.add(s[end])
        maximum = max(maximum, len(seen))



print(length_of_longest_substring("abcabcbb"))  # Expected 3
print(length_of_longest_substring("bbbbb"))     # Expected 1
print(length_of_longest_substring("pwwkew"))    # Expected 3
print(length_of_longest_substring(""))          # Expected 0
print(length_of_longest_substring("abba"))      # Expected 2
