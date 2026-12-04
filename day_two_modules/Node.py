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

    def get_distance_to_all_nodes(self, other_nodes):
        distance_dict = {}
        for node in other_nodes:
            distance_dict[node.data] = self.get_distance_to(node.data)
        return distance_dict