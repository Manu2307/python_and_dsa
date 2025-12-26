def balancing_parenthesis(s):
    par_dict = {')': '(', ']': '[', '}': '{'}
    stc = []
    for ch in s:
        if ch in par_dict.values():
            stc.append(ch)
        elif ch in par_dict:
            if stc and stc[-1] == par_dict[ch]:
                stc.pop()
            else:
                return False  # ❗ return False on mismatch
        else:
            return False  # (optional) handles invalid chars
    return stc == []  # ✅ empty stack means balanced
