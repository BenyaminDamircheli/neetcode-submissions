"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        original_to_clone = {}

        def clone(node):
            nonlocal original_to_clone
            if node is None:
                return None
            
            if node in original_to_clone:
                return original_to_clone[node]
            
            new_node = Node(node.val)
            original_to_clone[node] = new_node
            
            for nei in node.neighbors:
                n = clone(nei)
                new_node.neighbors.append(n)
            
            return new_node
        
        return clone(node)

        
        