"""
Given a 2d matrix that contains 0 - empty 1 - fresh fruit 2 - rotten fruit. Every minute if a fresh fruit is touching a rotten fruit horizontally or diagonally it becomes rotten. Return the miniumum number of minutes that must occur so that all fresh fruits become minimum. If impossible return -1 (if the rotten fruit isn't touching an fresh fruits)

Idea: We iterate through the 2d matrix and put the rotten fruit in a queue. We will put a tuple in the queue ((row, col), min)
minute will start from 0 and we will grid into queue with bfs and min + 1. If the grid at row col is 1, we will call bfs from there however if its a 0 we'll ignore that grid
At each iteartion we'll compared the min with res by max(min, res)f
min is minute btw
"""
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        que = deque()
        dirs = {"up": (0, 1), "down": (0, -1), "left": (-1, 0), "right": (1, 0)}
        res = 0
        fresh = 0 

        def bfs():
            nonlocal res
            nonlocal fresh 
            while que:
                cords, mins = que.pop()

                if cords[0] < 0 or cords[1] < 0 or cords[0] >= len(grid) or cords[1] >= len(grid[0]) or grid[cords[0]][cords[1]] == 0:
                    continue
                res = max(res, mins)
                if grid[cords[0]][cords[1]] == 1:
                    fresh -= 1
                grid[cords[0]][cords[1]] = 0

                for d in dirs.items():
                    que.appendleft(((cords[0]+d[1][0], cords[1] + d[1][1]), mins + 1))

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    que.append(((i,j), 0))
                if grid[i][j] == 1:
                    fresh += 1
        
        bfs()
        
        if fresh != 0:
            return -1
        else:
            return res

