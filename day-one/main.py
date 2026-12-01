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

def get_n_top_frequencies(freq_dict, n):
    top_n_frequency_array = []
    for i in range(n):
        top_freq = get_top_frequency(freq_dict)
        top_n_frequency_array.append(top_freq)
        freq_dict.pop(top_freq["key"])
    return top_n_frequency_array

        

with open("./id_array", "r") as file:
    content = file.read()

frequencies = get_frequency_of_array_values(content.split())

top = get_n_top_frequencies(frequencies, 3)

multi_value = 1
for i in top:
    multi_value = multi_value * int(i["key"])

print(multi_value)