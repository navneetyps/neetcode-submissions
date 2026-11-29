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
        head = Node(node.val)
        node_index = {node:head}
        vis = set()  
        queue = deque([node])
        while queue:
            curr = queue.popleft()
            if curr.val not in vis:
                # if curr not in node_index:
                #     node_index[curr] = Node(neigh.val)
                for neigh in curr.neighbors:
                    if neigh not in node_index:
                        node_index[neigh] = Node(neigh.val)
                    node_index[curr].neighbors.append(node_index[neigh])
                    queue.append(neigh)
                vis.add(curr.val)    
        return head