def balancign_paranthesis(str1):
    par_dict = {')': '(', ']' : '[', '}' : '{'}
    stc = []
    for i in str1:
        if i in par_dict.values():
            stc.append(i)
        else:
            if stc and stc[-1] == par_dict[i]:
                stc.pop()
    return stc == []

print(balancign_paranthesis("{{}}()"))