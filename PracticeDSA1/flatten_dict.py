nested_dict = {
    'a': 1,
    'b': {
        'c': 2,
        'd': {
            'e': 3
        }
    },
    'f': 4
}
result_dict = {}
def flatten_dict(nested_dict, pre_key=""):
    for key, value in nested_dict.items():
        if not isinstance(value, dict):
            if not pre_key:
                result_dict[key] = value
            else:
                result_dict[f"{pre_key}.{key}"] = value
        else:
            flatten_dict(value, f"{pre_key}.{key}" if pre_key else key)
    return result_dict
print(flatten_dict(nested_dict))

