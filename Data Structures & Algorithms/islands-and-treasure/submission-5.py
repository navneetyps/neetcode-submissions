class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        n,m = len(grid),len(grid[0])
        queue = deque()
        INF = 2147483647
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 0:
                    queue.append((i,j))
        dist = 0
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        vis = set()
        while queue:
            x,y = queue.popleft()
            for dx,dy in directions:
                xn,yn = x+dx,y+dy
                if (0 <= xn < n and 0 <= yn < m
                    and grid[xn][yn] == INF):
                    grid[xn][yn] = grid[x][y] + 1
                    queue.append((xn, yn))

        
        

