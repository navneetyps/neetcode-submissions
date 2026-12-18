class DSU:
    def __init__(self,n):
        self.parent = list(range(n))
        self.size = [1] * n
        
    def union(self,x,y):
        parent_x,parent_y = self.find(x),self.find(y)
        if parent_x == parent_y:
            return False
        if self.size[parent_x] < self.size[parent_y]:
            parent_x,parent_y = parent_y,parent_x
        self.parent[parent_y] = self.parent[parent_x]
        self.size[parent_x] += self.size[parent_y]
        return True

    def find(self,x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        dsu = DSU(len(edges))
        ans = []
        for u,v in edges:
            merge = dsu.union(u-1,v-1)
            if not merge:
                ans.append([u,v])
        return ans[-1]
