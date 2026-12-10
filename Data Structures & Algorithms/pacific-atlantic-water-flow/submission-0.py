"""
Given a 2d matrix that is a rectangular island where each grid stores the height of the coordinate above sea level. The top and left side is bordered by the pacific ocean and the bottom and right sides are bordered by the atlantic ocean
find all the cells where water can flow from the cell into both ocean
and return a 2d list in any order.

So when u place a water on a certain cordinate, it can flow to height that are less than it, and from that height it can flow to more heights below it, so we want to find if the water can reach one of these combinations of borders (top, bottom) (left, right) (top, right) (bottom, down). 

Idea: we can bfs from each coordinate and find if it reach both sides
however this is inefficient with runtime of O((m*n)^2)

Better solution: Instead of dfs of bfs from each indice we can traverse from the boundaries of the grid to coordinates that are higher than it
we have two set for each ocean and add the coordinate if the coord can reach that ocean
then afterward we check if the coord are in both or not
"""

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        pacific = set()
        atlantic = set()

        res = []
        direction = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        def dfs(r, c, ocean, prevHeight):

            if r < 0 or c < 0 or r >= len(heights) or c >= len(heights[0]) or heights[r][c] < prevHeight or (r,c) in ocean:
                return
            
            ocean.add((r, c))
            
            for d in direction:
                dfs(r+d[0], c+d[1], ocean, heights[r][c])

        for i in range(len(heights)):
            dfs(i, 0, pacific, heights[i][0])
            dfs(i, len(heights[i])-1, atlantic, heights[i][len(heights[i])-1])
        
        for i in range(len(heights[0])):
            dfs(0, i, pacific, heights[0][i])
            dfs(len(heights)-1, i, atlantic, heights[len(heights)-1][i])

        for i in range(len(heights)):
            for j in range(len(heights[0])):
                if (i, j) in pacific and (i, j) in atlantic:
                    res.append([i, j])
        
        return res
        
        