class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue = deque()
        n,m = len(grid),len(grid[0])
        travel = [(0,1),(1,0),(-1,0),(0,-1)]
        time = 0
        fresh = 0
        rotten = 0
        empty = 0
        for r in range(n):
            for c in range(m):
                if grid[r][c] == 2:
                    queue.append((r,c))
                    rotten+=1
                if grid[r][c] == 1:
                    fresh +=1
                if grid[r][c] == 0:
                    empty+=1
        if rotten + empty == n*m:
            return 0
        if fresh + empty == n*m:
            return -1    
        
        
        while queue:
            level_width = len(queue)
            for _ in range(level_width):
                x,y = queue.popleft()
                if grid[x][y] == 1:
                    grid[x][y] = 2
                for i,j in travel:
                    xn,yn = x+i,y+j
                    if 0<= xn <n and 0<=yn<m and grid[xn][yn] == 1:
                        grid[xn][yn] = 2
                        fresh-=1
                        queue.append((xn,yn))
                        
            time +=1
        if fresh == 0:
            return time - 1
        else:
            return -1
