class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        row = len(grid)
        col = len(grid[0])
        result = 0
        visited = []
        for i in range(row):
            visited.append([False] * col)
        
        def dfs(r,c):
            nonlocal area
            if r not in range(row) or c not in range(col): return
            if grid[r][c] == 1 and visited [r][c] == False:
                visited[r][c] = True
                area += 1
                dfs(r+1,c)
                dfs(r-1,c)
                dfs(r,c+1)
                dfs(r,c-1)

        for i in range(row):
            for j in range(col):
                area = 0
                if grid[i][j] == 1 and visited[i][j] == False:
                    dfs(i,j)
                result = max(result, area)
        return result