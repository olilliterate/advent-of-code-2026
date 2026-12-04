from day_two_modules.Node import Node
from day_two_modules import traverse_linked_list
from day_one_modules import frequencies

# Create nodes
red = Node("r")
orange = Node("o")
yellow = Node("y")
green = Node("g")
blue = Node("b")
violet = Node("v")

# Link nodes
red.next = orange
orange.next = yellow
yellow.next = green
green.next = blue
blue.next = violet
violet.next = red

# Get file data
with open("./day_two_modules/robot_program", "r") as file:
    program = file.read()


current_waypoint = red
distance = 0
for color in program:
    distance_to_add, current_waypoint = traverse_linked_list.traverse_circular_linked_list(current_waypoint, end_point=color)
    distance += distance_to_add

print(distance)


# Challenge two

linked_list = [red, orange, yellow, green, blue, violet]
waypoint_frequencies = frequencies.get_frequency_of_array_values(list(program))
start_node = list(program)[0]

distance_dictionary = red.get_distance_to_all_nodes(linked_list)
print(waypoint_frequencies, distance_dictionary)
for node in linked_list:
    distance_dictionary = node.get_distance_to_all_nodes(linked_list)

test_string = "r" * 118 + "v" * 200 + "b" * 123 + "g" * 269 + "y" * 0 + "o" * 287


current_waypoint = red
distance = 0
for color in test_string:
    distance_to_add, current_waypoint = traverse_linked_list.traverse_circular_linked_list(current_waypoint, end_point=color)
    distance += distance_to_add

print(distance)