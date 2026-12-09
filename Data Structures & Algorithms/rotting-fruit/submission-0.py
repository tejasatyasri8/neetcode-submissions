class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        directions=[(0,-1),(0,1),(1,0),(-1,0)]
        rows=len(grid)
        cols=len(grid[0])
        q=deque()
        visited=[[False]*cols for i in range(rows)]
        count=0
        n_f=0
        for i in range(rows):
            for j in range(cols):
                if(grid[i][j]==2):
                    visited[i][j]=True
                    q.append((i,j))
                if(grid[i][j]==1):
                    n_f+=1
        if(n_f)==0:
            return 0
        n_f_v=0
        while(q):
            found=False
            size=len(q)
            for i in range(size):
                r,c=q.popleft()
                for dr,dc in directions:
                    nr=r+dr
                    nc=c+dc
                    if(0<=nr<rows and 0<=nc<cols):
                        if(grid[nr][nc]!=0 and not visited[nr][nc] ):
                            if(grid[nr][nc]==1):
                                visited[nr][nc]=True
                                n_f_v+=1
                                grid[nr][nc]=2
                                q.append((nr,nc))
                                found=True
                            elif(grid[nr][nc]==2):
                                visited[nr][nc]=True
                                q.append((nr,nc))
            if found:
                count+=1
        if(n_f==n_f_v):
            return count
        else:
            return -1



