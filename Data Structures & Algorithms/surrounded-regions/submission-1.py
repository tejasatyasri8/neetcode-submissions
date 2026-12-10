class Solution:
    def solve(self, board: List[List[str]]) -> None:
        directions=[(-1,0),(1,0),(0,1),(0,-1)]
        rows=len(board)
        cols=len(board[0])
        visited=[[False]*cols for _ in range(rows)]
        q=deque()
        for i in range(rows):
            if board[i][0]=="O":
                visited[i][0]=True
                q.append((i,0))
        for i in range(rows):
            if board[i][cols-1]=="O":
                visited[i][cols-1]=True
                q.append((i,cols-1))
        for i in range(1,cols-1):
            if board[0][i]=="O":
                visited[0][i]=True
                q.append((0,i))
        for i in range(1,cols-1):
            if(board[rows-1][i]=="O"):
                visited[rows-1][i]=True
                q.append((rows-1,i))
        while q:
            r,c=q.popleft()
            for dr,dc in directions:
                nr=r+dr
                nc=c+dc
                if(0<=nr<rows and 0<=nc<cols):
                    if not visited[nr][nc]:
                        visited[nr][nc]=True
                        if(board[nr][nc]=="O"):
                            q.append((nr,nc))
        for i in range(1,rows-1):
            for j in range(1,cols-1):
                if not visited[i][j] and board[i][j]=="O":
                    board[i][j]="X"

                    


            