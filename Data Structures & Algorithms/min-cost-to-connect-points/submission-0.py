class DSU:
    def __init__(self,n:int):
        self.parent = list(range(n))
        self.size = [1] * n
    def find(self,x:int):
        if x != self.parent[x]:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    def union(self,x:int,y:int):
        parent_x,parent_y = self.find(x),self.find(y)
        if parent_x == parent_y:
            return False
        if self.size[parent_x] > self.size[parent_y]:
            parent_x,parent_y = parent_y,parent_x
        self.parent[parent_x] = parent_y
        self.size[parent_y] += self.size[parent_x]
        return True

class Solution:
    def manhattanDistance(self,p1,p2)->int:
        return abs(p1[0]-p2[0]) + abs(p1[1]-p2[1])

    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        edges = []
        dsu = DSU(n)
        mst = []
        cost = 0
        for i in range(n):
            for j in range(i+1,n):
                edges.append((i,j,self.manhattanDistance(points[i],points[j])))
        edges.sort(key = lambda x:x[2])
        for p1,p2,dist in edges:
            merged = dsu.union(p1,p2)
            if merged == False:
                continue
            else:
                cost += dist
                mst.append(p1)
                mst.append(p2)
        return cost    


