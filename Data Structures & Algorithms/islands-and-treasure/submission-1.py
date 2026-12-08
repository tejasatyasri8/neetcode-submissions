class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # directions=[(-1,0),(1,0),(0,-1),(0,1)]
        # def bfs(i,j):
        #     count=0
        #     q=deque()
        #     q.append([i,j])
        #     visited=[[False]*len(grid[0]) for _ in range(len(grid))]
        #     found=False
        #     visited[i][j]=True
        #     while q:
        #         size=len(q)
        #         for x in range(size):
        #             r,c=q.popleft()
        #             for dr,dc in directions:
        #                 nr=r+dr
        #                 nc=c+dc
        #                 if(0<=nr<len(grid) and 0<=nc<len(grid[0])):
        #                     if not visited[nr][nc] and grid[nr][nc]!=-1:
        #                         if(grid[nr][nc]==0):
        #                             return count+1
        #                         else:
        #                             visited[nr][nc]=True
        #                             q.append([nr,nc])
        #         count+=1
        #     return -1
        # for i in range(len(grid)):
        #     for j in range(len(grid[0])):
        #         if(grid[i][j]==2147483647):
        #             grid[i][j]=bfs(i,j)
        rows=len(grid)
        cols=len(grid[0])
        directions=[(-1,0),(1,0),(0,1),(0,-1)]
        visited=[[False]*cols for _ in range(rows)]
        q=deque()
        for i in range(rows):
            for j in range(cols):
                if(grid[i][j]==0):
                    visited[i][j]=True
                    q.append((i,j))
        while q:
            r,c=q.popleft()
            for dr,dc in directions:
                nr=r+dr
                nc=c+dc
                if(0<=nr<rows and 0<=nc<cols):
                    if(grid[nr][nc]!=-1 and not visited[nr][nc]):
                        q.append((nr,nc))
                        visited[nr][nc]=True
                        grid[nr][nc]=grid[r][c]+1
            
