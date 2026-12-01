class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        for i in range(9):
            seen = set()
            for j in range(9):
                if board[i][j] == ".":
                    continue
                elif board[i][j] in seen:
                    print("Row", i, j)
                    return False
                else:
                    seen.add(board[i][j])

        for j in range(9):
            seen = set()
            for i in range(9):
                if board[i][j] == ".":
                    continue
                elif board[i][j] in seen:
                    print("Column", i, j)
                    return False
                else:
                    seen.add(board[i][j])

        seen = [[set() for _ in range(3)] for _ in range(3)]
        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    continue
                elif board[i][j] in seen[i//3][j//3]:
                    print("Square", i, j)
                    return False
                else:
                    seen[i//3][j//3].add(board[i][j])
        
        return True
        
