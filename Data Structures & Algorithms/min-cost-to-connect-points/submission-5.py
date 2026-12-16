import heapq
# Using Prim's algorithm
class Solution:
    def manhattanDistance(self,p1,p2)->int:
        return abs(p1[0]-p2[0]) + abs(p1[1]-p2[1])

    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        cost = 0
        key = [float('inf')] * n
        parent = [None] * n
        in_mst = [False] * n
        edges = defaultdict(list)
        for i in range(n):
            for j in range(i,n):
                edges[i].append((self.manhattanDistance(points[i],points[j]),j))
                edges[j].append((self.manhattanDistance(points[i],points[j]),i))
        pq = [(0,0)]
        while pq:
            w,u = heapq.heappop(pq)
            if in_mst[u]:
                continue
            in_mst[u] = True
            cost += w
            #if mst needed
            # if parent[u] is not None:
            #     mst.append((parent[u],u,w))
            for w1,v in edges[u]:
                if not in_mst[v] and w1< key[v]:
                    key[v] = w1
                    parent[v] = u
                    heapq.heappush(pq,(w1,v))
        if not all(in_mst):
            return None
        return cost

        

