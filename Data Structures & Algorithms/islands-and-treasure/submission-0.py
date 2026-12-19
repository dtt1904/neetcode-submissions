class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        step = 0
        q = deque()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0:
                    q. append((i,j))
        while q:
            step += 1
            for k in range(len(q)):
                i,j = q.popleft()
                if 0<=i+1<len(grid):
                    if grid[i+1][j] == 2147483647:
                        grid[i+1][j] = step
                        q.append((i+1,j))
                if 0<=j-1<len(grid[0]):
                    if grid[i][j-1] == 2147483647:
                            grid[i][j-1] = step
                            q.append((i,j-1))
                if 0<=i-1<len(grid):
                    if grid[i-1][j] == 2147483647:
                            grid[i-1][j] = step
                            q.append((i-1,j))
                if 0<=j+1<len(grid[0]):
                    if grid[i][j+1] == 2147483647:
                            grid[i][j+1] = step
                            q.append((i,j+1))