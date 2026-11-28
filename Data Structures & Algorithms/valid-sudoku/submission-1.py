"""
Given a 2d matrix that represents a sudoku board, find out if its valid
the number in each row, col, and subsquare are unique
Idea: we are gonna have a list for both col and row, each indice containing a set, this way we can check if each row and col are valid
We also need a way to check if each of the 9 squares are also valid
We can use a hashmap, the key representing one of the square and the
value to be a set with the seen numbers
"""
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        seenrows = [set() for i in range(len(board))]
        seencols = [set() for i in range(len(board[0]))]
        mp = defaultdict(set)

        for i in range(len(board)):

            for j in range(len(board[0])):
                if board[i][j] == '.':
                    continue
                if board[i][j] in seenrows[i] or board[i][j] in seencols[j] or board[i][j] in mp[(i//3, j//3)]:
                    return False

                seenrows[i].add(board[i][j])
                seencols[j].add(board[i][j])
                mp[(i//3, j//3)].add(board[i][j])
        
        return True