class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = deque()
        result = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    q.append((i,j))
        while q:
            for k in range(len(q)):
                i,j = q.popleft()
                if 0<=i-1<len(grid) and 0<=j<len(grid[0]):
                    if grid[i-1][j] == 1:
                        grid[i-1][j] = 2
                        q.append((i-1,j))
                if 0<=i<len(grid) and 0<=j+1<len(grid[0]):
                    if grid[i][j+1] == 1:
                        grid[i][j+1] = 2
                        q.append((i,j+1))
                if 0<=i+1<len(grid) and 0<=j<len(grid[0]):
                    if grid[i+1][j] == 1:
                        grid[i+1][j] = 2
                        q.append((i+1,j))
                if 0<=i<len(grid) and 0<=j-1<len(grid[0]):
                    if grid[i][j-1] == 1:
                        grid[i][j-1] = 2
                        q.append((i,j-1))
            if q: result += 1
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1: return -1
        return result