class Solution(object):
    def isValidSudoku(self, board):
        #validating the rows
        for i in range(9):
            s = set()
            for j in range(9):
                if board[i][j] in s:
                    return False
                elif board[i][j] != '.':
                    s.add(board[i][j])

        #validating the columns
        for i in range(9):
            s = set()
            for j in range(9):
                if board[j][i] in s :
                    return False
                elif board[j][i] != '.':
                    s.add(board[j][i])

        #validating the 3*3 boxes
        starts = [(0,0), (0,3), (0,6), (3,0),(3,3),(3,6),(6,0),(6,3),(6,6) ]

        for i , j in starts:
            s= set()
            for row in range(i, i+3):
                for column in range(j, j+3):
                    if board[row][column] in s:
                        return False
                    elif board[row][column] != '.':
                        s.add(board[row][column])
        return True
