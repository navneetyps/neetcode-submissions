class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        edges = defaultdict(list)
        for u,v,t in times:
            edges[u].append((v,t))
        dist = [float('inf')] * (n + 1)
        dist[0] = 0
        dist[k] = 0
        heap = [(0, k)]
        visited = set()
        while heap:
            d,curr = heapq.heappop(heap)
            if d > dist[curr]:
                continue
            for v, t in edges[curr]:
                new_dist = d + t
                if new_dist < dist[v]:
                    dist[v] = new_dist
                    heapq.heappush(heap, (new_dist, v))
        print(dist)
        if max(dist[1:]) == float('inf'):
            return -1
        else:
            return max(dist[1:])    
