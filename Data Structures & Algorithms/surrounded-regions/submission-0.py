"""
Given a m x n matrix contains 'x' and 'o', replace a region (o's connected) if its surrounded by x's horizontally and vertically and any of them are on the edges of the board

Idea: We itearte through the edges of the matrix, when we reach a o on the edge we dfs and find all the o's connected to it and mark them
Afterward we iterate through the array again where we swap the 'o's that haven't been marked
"""
class Solution:
    def solve(self, board: List[List[str]]) -> None:
        
        seen = set()
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        def dfs(r, c):
            if r < 0 or c < 0 or r >= len(board) or c >= len(board[0]) or board[r][c] == 'X' or (r, c) in seen:
                return
            
            seen.add((r,c))
            for d in directions:
                dfs(r+d[0], c+d[1])
        
        
        for i in range(len(board)):
            if board[i][0] == 'O':
                dfs(i, 0)
            if board[i][-1] == 'O':
                dfs(i, len(board[0])-1)
        
        for i in range(len(board[0])):
            if board[0][i] == 'O':
                dfs(0, i)
            if board[-1][i] == 'O':
                dfs(len(board)-1, i)

        for i in range(len(board)):
            for j in range(len(board[i])):
                if (i,j) not in seen and board[i][j] == 'O':
                    board[i][j] = 'X'