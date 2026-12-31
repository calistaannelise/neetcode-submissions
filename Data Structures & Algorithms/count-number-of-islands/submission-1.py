class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = [[False]*len(grid[0]) for _ in range(len(grid))]
        ret = 0
        
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if not visited[i][j] and grid[i][j] == "1":
                    ret += 1
                    self.markIsland(grid, visited, i, j)
        return ret
    
    def markIsland(self, grid, visited, row, col):
        if row < 0 or col < 0 or row >= len(grid) or col >= len(grid[0]) or visited[row][col] or grid[row][col] == "0":
            return
        
        visited[row][col] = True
        self.markIsland(grid, visited, row + 1, col)
        self.markIsland(grid, visited, row - 1, col)
        self.markIsland(grid, visited, row, col + 1)
        self.markIsland(grid, visited, row, col - 1)
        