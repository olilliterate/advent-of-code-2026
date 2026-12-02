from Node import Node
from traverse_linked_list import traverse_circular_linked_list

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
with open("./robot_program", "r") as file:
    program = file.read()


current_waypoint = red
distance = 0
for color in program:
    distance_to_add, current_waypoint = traverse_circular_linked_list(current_waypoint, end_point=color)
    distance += distance_to_add

print(distance)