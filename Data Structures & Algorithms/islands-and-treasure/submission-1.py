"""
Given a 2d array mxn where each point can be one of three things
-1 which defines a water we can't traverse
0 which is a tresaure chest
INF which is a land cell that can be traversed
we want to fill the land cell with the distances from nthe closest treasure chest if it can reach it

Idea: We traverse the matrix, and when we land on a infinity element
we want to traverse to other infinities until we land on a treasure
how do we traverse and keep track of the nearest treasure?
We can dfs all 4 directions only keeping the minimum distance to each treasure

New Idea: Instead of trying to find the minimum distance starting from a inifinity, we can start from the treasure chest and iterate throughout the whole matrix, we can keep a count distance that increases every time we call dfs, so that we find the distance of all the land to that treasure, when we land on another treasure chest we can do that same thing but in the dfs we can do min(distance, and the grid itself)
"""

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        visit = set()
        q = deque()

        def addCell(r, c):
            if (min(r, c) < 0 or r == ROWS or c == COLS or
                (r, c) in visit or grid[r][c] == -1
            ):
                return
            visit.add((r, c))
            q.append([r, c])

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    q.append([r, c])
                    visit.add((r, c))

        dist = 0
        while q:
            for i in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = dist
                addCell(r + 1, c)
                addCell(r - 1, c)
                addCell(r, c + 1)
                addCell(r, c - 1)
            dist += 1