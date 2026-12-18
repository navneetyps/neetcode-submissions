class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        dist = [float('inf')] * n
        dist[src] = 0
        for _ in range(k+1):
            updated = False
            temp_dist = {}
            for u,v,w in flights:
                if dist[u] != float('inf') and dist[u] + w < temp_dist.get(v, dist[v]):
                    temp_dist[v] = dist[u] + w
                    updated = True
            if updated == False:
                break
            for v in temp_dist:
                dist[v] = temp_dist[v]
        if dist[dst] == float('inf'):
            return -1
        return dist[dst]