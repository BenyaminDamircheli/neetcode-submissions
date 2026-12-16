"""
m = number of rows
n = number of cols
L = len(word)

Time: O(m * n * 3^L)
Space: O(L)
"""

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])

        def search(row, col, index):
            if (row < 0 or col < 0 or row >= ROWS or col >= COLS):
                return False
            if board[row][col] != word[index]:
                return False
            if index == len(word) - 1:
                return True
            
            letter = board[row][col]
            board[row][col] = "#"
            found = (
                search(row + 1, col, index + 1) or
                search(row - 1, col, index + 1) or
                search(row, col + 1, index + 1) or
                search(row, col - 1, index + 1)
            )
            board[row][col] = letter


            return found
        
        for row in range(ROWS):
            for col in range(COLS):
                if search(row, col, 0):
                    return True
        
        return False



            
            
            
            
            


