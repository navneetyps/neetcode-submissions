"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return
        node_index = {node:Node(node.val)}
        queue = deque([node])
        while queue:
            curr = queue.popleft()
            # if curr.val not in vis:
            for neigh in curr.neighbors:
                if neigh not in node_index:
                    node_index[neigh] = Node(neigh.val)
                    queue.append(neigh)
                node_index[curr].neighbors.append(node_index[neigh])
                   
        return node_index[node]