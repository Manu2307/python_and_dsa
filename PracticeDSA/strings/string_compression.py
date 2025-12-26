def compress_string(s):
    if not s:
        return ""
    count = 1
    result = ""
    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            count += 1
        else:
            result += f"{s[i - 1]}[{count}]"
            count = 1
    result += f"{s[-1]}[{count}]"
    return result


# 🔹 Sample Tests
print(compress_string("aaabbaaaa"))   # Expected: "a[3]b[2]a[4]"
print(compress_string("aabb"))        # Expected: "a[2]b[2]"
print(compress_string("abcd"))        # Expected: "a[1]b[1]c[1]d[1]"
print(compress_string(""))            # Expected: ""
