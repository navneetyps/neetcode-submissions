class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = defaultdict(list)
        for item in prerequisites:
            graph[item[0]].append(item[1])
        self.visited = set()

        def dfs(key,path):
            if key in path:
                return False
            if key in self.visited:
                return True
            path.add(key)
            for pre in graph[key]:
                if not dfs(pre, path):
                    return False
            path.remove(key)
            self.visited.add(key)
            return True

        for key in range(numCourses):
            ans = dfs(key,set())        
            if not ans:
                return ans
        return True
        