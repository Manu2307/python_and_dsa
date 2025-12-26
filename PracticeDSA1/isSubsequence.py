def is_subsequence(sub, original):
    i = j = 0
    while i < len(sub) and j < len(original):
        if sub[i] == original[j]:
            i += 1
        j += 1
    return len(sub) == i
print(is_subsequence("abbc", "ahbgdc"))