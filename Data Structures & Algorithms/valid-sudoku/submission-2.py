import collections

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # always 9 x 9
        # satisfy 3 rules
        # each row and col should be unique -> 2 rules
        # each 3 x 3 box should be unique -> 3rd rule

        rows = {i : set() for i in range(9)}
        cols = collections.defaultdict(set)
        three_squares = collections.defaultdict(set)

        for i in range(9):
            for j in range(9):

                if board[i][j] == '.':
                    continue
                
                if (
                    board[i][j] in rows[i] or
                    board[i][j] in cols[j] or # normal dict -> keyerror
                    board[i][j] in three_squares[(i//3,j//3)]
                ):
                    return False
                
                rows[i].add(board[i][j])
                cols[j].add(board[i][j])
                three_squares[(i//3,j//3)].add(board[i][j])

        return True