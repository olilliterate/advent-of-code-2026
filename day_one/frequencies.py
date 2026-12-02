def get_frequency_of_array_values(arr):
    frequency_dict = {}
    for value in arr:
        frequency_dict[value] = frequency_dict.get(value, 0) + 1
    return frequency_dict

def get_top_frequency(freq_dict):
    top_freq = {"key": "", "occurrences": 0}
    for value,count in freq_dict.items():
        if count > top_freq["occurrences"]:
            top_freq["key"] = value
            top_freq["occurrences"] = count

    return top_freq

def get_bottom_frequency(freq_dict):
    bottom_freq = {"key": "", "occurrences": float("inf")}
    for value,count in freq_dict.items():
        if count < bottom_freq["occurrences"]:
            bottom_freq["key"] = value
            bottom_freq["occurrences"] = count

    return bottom_freq

def get_n_top_frequencies(freq_dict, n):
    top_n_frequency_array = []
    for i in range(n):
        top_freq = get_top_frequency(freq_dict)
        top_n_frequency_array.append(top_freq)
        freq_dict.pop(top_freq["key"])
    return top_n_frequency_array

        
def get_n_bottom_frequencies(freq_dict, n):
    bottom_n_frequency_array = []
    for i in range(n):
        bottom_freq = get_bottom_frequency(freq_dict)
        bottom_n_frequency_array.append(bottom_freq)
        freq_dict.pop(bottom_freq["key"])
    return bottom_n_frequency_array