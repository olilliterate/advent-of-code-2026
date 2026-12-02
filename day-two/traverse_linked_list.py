from Node import Node

def traverse_circular_linked_list(starting_node: Node, end_point):
    # Start from on because we want to circle
    steps = 1
    current_node = starting_node
    while (current_node.next.data != end_point):
        steps += 1
        current_node = current_node.next

    return steps, current_node.next