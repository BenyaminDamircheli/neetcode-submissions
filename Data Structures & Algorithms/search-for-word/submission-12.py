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

        def dfs(row, col, i):
            if i == len(word):
                return True
            if (
                not (0 <= row < ROWS and 0 <= col < COLS) 
                or board[row][col] != word[i]
                or board[row][col] == "#"
            ):
                return False

            c = board[row][col]
            board[row][col] = "#"
            found = (
                dfs(row + 1, col, i + 1)
                or dfs(row - 1, col, i + 1)
                or dfs(row, col + 1, i + 1)
                or dfs(row, col - 1, i + 1)
            )

            board[row][col] = c
            return found

        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r, c, 0):
                    return True

        return False
