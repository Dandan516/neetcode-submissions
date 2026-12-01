class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        res = True
        row_seen = [set() for _ in range(9)]
        column_seen = [set() for _ in range(9)]
        square_seen = [set() for _ in range(9)]
        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    continue
                elif board[i][j] in row_seen[i] or board[i][j] in column_seen[j] or board[i][j] in square_seen[3*(i//3) + j//3]:
                    res = False
                else:
                    row_seen[i].add(board[i][j])
                    column_seen[j].add(board[i][j])
                    square_seen[3*(i//3) + j//3].add(board[i][j])
        
        return res
        
