def merge_dicts(dict1, dict2):
    merged = dict1.copy()
    merged.update(dict2)
    return merged

def run_1():
    dict1 = {'a': 1, 'b': 2}
    dict2 = {'b': 3, 'c': 4}
    merged_dict = merge_dicts(dict1, dict2)

    print("\nExample 1\n---------")
    print("dict1:", dict1)
    print("dict2:", dict2)
    print("Merged:", merged_dict)
    print("If both have the same key, the second dictionary’s value overwrites the first one.")

def run_2():
    dict1 = {'x': 1, 'y': 2}
    dict2 = {'y': 5, 'z': 9}
    merged = {**dict1, **dict2}

    print("\nExample 2\n---------")
    print("dict1:", dict1)
    print("dict2:", dict2)
    print("Merged:", merged)

def run_3():
    dict1 = {'a': 1, 'b': 2}
    dict2 = {'c': 20, 'd': 30}
    merged = dict1 | dict2

    print("\nExample 3\n---------")
    print("dict1:", dict1)
    print("dict2:", dict2)
    print("Merged:", merged)
