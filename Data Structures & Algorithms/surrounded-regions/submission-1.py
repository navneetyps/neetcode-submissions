class Solution:
    def solve(self, board: List[List[str]]) -> None:
        n,m = len(board),len(board[0])
        self.vis = set()
        self.travel = [(1,0),(-1,0),(0,1),(0,-1)]

        def dfs(r,c):
            if (r,c) not in self.vis and 0<=r<n and 0 <= c<m and board[r][c]=='O':
                board[r][c] = 'S'
                for x,y in self.travel:
                    dfs(r+x,c+y)
        
        for i in range(0,n):
            if board[i][0] == 'O':
                dfs(i,0)
            if board[i][m-1] == 'O':    
                dfs(i,m-1)
        for j in range(0,m):
            if board[0][j] == 'O':
                dfs(0,j)
            if board[n-1][j] == 'O':    
                dfs(n-1,j)
        for i in range (n):
            for j in range(m):
                if board[i][j] == 'O':
                    board[i][j] = 'X'
                if board[i][j] == 'S':
                    board[i][j] = 'O'
        
