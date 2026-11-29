class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        n,m = len(grid),len(grid[0])
        queue = deque()
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 0:
                    queue.append((i,j))
        dist = 0
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        vis = set()
        while queue:
            level_size = len(queue)
            for _ in range(level_size):
                x,y = queue.popleft()
                if (x,y) not in vis and grid[x][y] >= 0:
                    vis.add((x,y))
                    grid[x][y] = min(dist,grid[x][y])
                    for i,j in directions:
                        xn,yn = x+i,y+j
                        if xn >=0 and xn < n and yn >=0 and yn < m and grid[xn][yn]>0:
                            queue.append((xn,yn))
            dist+=1

        
        

