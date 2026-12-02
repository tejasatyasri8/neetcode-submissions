class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        max_count=0
        def dfs(row,col):
            count=0
            if(row<0 or row>=len(grid)):
                return 0
            if(col<0 or col>=len(grid[0])):
                return 0
            if(grid[row][col]==0 or grid[row][col]==-1):
                grid[row][col]=-1
                return 0
            if(grid[row][col]==1):
                grid[row][col]=-1
                count+=1
           
            count+=dfs(row+1,col)
            count+=dfs(row-1,col)
            count+=dfs(row,col+1)
            count+=dfs(row,col-1)
            return count
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                max_count = max(max_count, dfs(r, c))
        return max_count
