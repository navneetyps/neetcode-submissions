class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        edges = defaultdict(list)
        for u,v in tickets:
            edges[u].append(v)
        for key in edges:
            edges[key].sort(reverse=True)
        print(edges)
        path = []
        def dfs(node):
            while edges[node]:
                dest = edges[node].pop()
                dfs(dest)
            path.append(node)
        dfs("JFK")
        return path[::-1]
                

