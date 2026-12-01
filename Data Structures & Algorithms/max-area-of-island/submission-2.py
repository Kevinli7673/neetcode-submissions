"""
Given a 2d matrix which contains 0 (water) and 1 (land) find the biggest connecting 1s. 1s are only connected horizontally or vertically

Idea: We iterate through each indice in the matrix, for iteartion
we check if the current indice we're at contains a 1 or not, if so we can call a helper dfs function that recursively spans out to all connecting ones and return the size. 
"""
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        res = 0
        direction = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        def dfs(row, col):
            
            if row >= len(grid) or col >= len(grid[0]) or row < 0 or col < 0 or grid[row][col] == 0:
                return 0
            grid[row][col] = 0

            size = 1
            for d in direction:
                size += dfs(row+d[0], col+d[1])
            
            return size

        for i in range(len(grid)):

            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    res = max(dfs(i, j), res)
            
        return res
