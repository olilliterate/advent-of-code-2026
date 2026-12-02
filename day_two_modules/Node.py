class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
    
    def get_distance_to(self, other_node):
        distance = 1
        current_node = self
        while (current_node.next.data != other_node):
            distance += 1
            current_node = current_node.next
        return distance