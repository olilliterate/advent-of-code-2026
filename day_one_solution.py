from day_one_modules.frequencies import *
with open("./day_one_modules/id_array", "r") as file:
    content = file.read()

id_frequencies = get_frequency_of_array_values(content.split())

top = get_n_top_frequencies(id_frequencies, 3)
bottom = get_n_bottom_frequencies(id_frequencies, 3)

top_multi_value = 1
for i in top:
    top_multi_value = top_multi_value * int(i["key"])

bottom_multi_value = 1
for i in bottom:
    bottom_multi_value = bottom_multi_value * int(i["key"])

print(top_multi_value, bottom_multi_value)