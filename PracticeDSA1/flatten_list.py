result = []


def flatten_list(input):
    for i in input:
        if not isinstance(i, list):
            result.append(i)
        else:
            flatten_list(i)
    return result


print(flatten_list([1, 3, [4, 5], 6, [4, 5, 9]]))


