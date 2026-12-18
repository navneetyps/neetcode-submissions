class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        self.parent = list(range(n))
        self.size = [1] * n 

        def union(x,y):
            parent_x,parent_y = find(x),find(y)
            if parent_x == parent_y:
                return False
            if self.size[parent_x] < self.size[parent_y]:
                parent_x,parent_y = parent_y,parent_x
            self.parent[parent_y] = self.parent[parent_x]
            self.size[parent_x] += self.size[parent_y]
            return True

        def find(x):
            if self.parent[x] != x:
                self.parent[x] = find(self.parent[x])
            return self.parent[x]
        
        for x,y in edges:
            _ = union(x,y)
        ans = set()
        for i in range(n):
            ans.add(find(i))
        # return 1
        return len(ans)
        