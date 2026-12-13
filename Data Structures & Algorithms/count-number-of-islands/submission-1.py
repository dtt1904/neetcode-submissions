class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        row = len(grid)
        col = len(grid[0])
        count = 0
        visited = []
        for i in range(row):
            visited.append([False] * col)
        def dfs(r,c):
            if r not in range(row) or c not in range(col): return
            if grid[r][c] == "1" and visited[r][c] == False:
                visited[r][c] = True
                dfs(r+1,c)
                dfs(r,c-1)
                dfs(r-1,c)
                dfs(r,c+1)
        
        for i in range(row):
            for j in range(col):
                if grid[i][j] == "1" and visited[i][j] == False:
                    count += 1
                    dfs(i,j)
        return count