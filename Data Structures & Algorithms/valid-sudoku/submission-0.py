class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row = []
        col = []
        box = []
        for i in range(9):
            row.append(set())
            col.append(set())
            box.append(set())
        for i in range(9):
            for j in range(9):
                k = (i//3) * 3 + (j//3)
                if board[i][j] == ".": continue
                if board[i][j] not in row[i] and board[i][j] not in col[j] and board[i][j] not in box[k]:
                    row[i].add(board[i][j])
                    col[j].add(board[i][j])
                    box[k].add(board[i][j])
                else: 
                    return False
        return True
