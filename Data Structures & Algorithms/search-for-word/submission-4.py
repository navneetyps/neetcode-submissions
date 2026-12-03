class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        n,m = len(board),len(board[0])
        size = len(word)
        directions = [(0,1),(1,0),(-1,0),(0,-1)]
        self.answer = False
        vis = set()
        def dfs(x:int,y:int,index:int):
            if self.answer:
                return
            if 0<=x<n and 0<=y<m and board[x][y] == word[index] and (x,y) not in vis:
                if index == size - 1:
                    self.answer = True
                    return
                vis.add((x,y))
                for i,j in directions:
                    dfs(x+i,y+j,index+1)
                vis.remove((x,y))
            return
        
        for i in range(n):
            for j in range(m):
                if board[i][j] == word[0]:
                    dfs(i,j,0)
        return self.answer
                
            
                 