class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        column_sets = [set(), set(), set(), set(), set(), set(), set(), set(),      set()]
        box_sets = [[set(), set(), set()], [set(), set(), set()], [set(), set(),     set()]]

        for r in range(9):
            seen_rows = set()
            for c in range(9):
                j = r // 3
                k = c // 3
                if board[r][c] == ".":
                    continue 
                if board[r][c] in seen_rows:
                    return False
                if board[r][c] in column_sets[c]:
                    return False
                if board[r][c] in box_sets[r//3][c//3]:
                    return False                
                else:
                    seen_rows.add(board[r][c])
                    column_sets[c].add(board[r][c])
                    box_sets[r//3][c//3].add(board[r][c])
        return True 