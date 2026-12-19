class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indegree = [0] * numCourses
        edges = defaultdict(list)
        ans = list()
        for u,v in prerequisites:
            edges[v].append(u)
            indegree[u] +=1
        queue = deque(i for i in range(numCourses) if indegree[i] == 0)
        while queue:
            u = queue.popleft()
            ans.append(u)
            for v in edges[u]:
                indegree[v]-=1
                if indegree[v] == 0:
                    queue.append(v)
        if len(ans) == numCourses:
            return ans
        return []
        